# RTX A6000 服务器服务概况

> 本文件记录服务器 `k3s-infra-01`（RTX A6000）的基本硬件与已有服务现状。

## Benchmark Docker 执行位置与目录

- ModelRouter 的 Docker Benchmark、真实候选动作与原测试只在 A6000 执行；Mac 仅用于源码、分析、SSH控制和结果查看，不再本机启动测试容器。
- 复用服务器 `/home/syy/路由/` 主工程。执行记录放在原 `our-project/results/iterations/<迭代>/`，依赖沿专用 Benchmark 运行环境管理，不改变训练或 Serving 环境，不另建工作区。
- 每轮结束删除该轮任务容器；镜像只有明确后续用途才保留，不再使用的及时删除。保留原测试记录、私有轨迹、请求、版本与镜像名称，需要时从原仓库重新拉取。
- 2026-11-03：syy 未加入 Docker 访问组，`/var/run/docker.sock` 拒绝访问，sudo 需要密码；个人 Rootless Docker 缺 newuidmap/newgidmap。权限未具备时报告实际问题，不改回 Mac 执行。
- 2026-11-04：syy 用户空间 Docker 已可用，执行采用 `DOCKER_HOST=unix:///home/syy/路由/.runtime/docker-vm/docker.sock` 或 `docker --context modelrouter-a6000-user`。原系统 socket 权限不变；不再把它当作无法运行 Benchmark 的原因。虚拟机手工启动、4核/8GiB、CPU TCG，不用共享GPU；访问与启动资料沿原服务器维护 Skill。

---

## 1. 连接信息

| 项           | 值                                      |
| ----------- | -------------------------------------- |
| 连接方式      | 校内密钥直连；校外 `a6000-offcampus` 经101跳板 |
| Host        | `10.16.15.202`                         |
| User / Port | `syy` / 22                             |
| 主机名         | `k3s-infra-01`                         |
| 认证方式      | 密钥认证                                |
| 私钥路径      | `~/.ssh/id_ed25519_remote_server`      |

校外执行 `ssh a6000-offcampus`；原评测控制器加 `--ssh-host a6000-offcampus`，结果同步使用同一别名。A6000认证仍由本机密钥完成，校外不绑定`en0`；校内原命令与默认目标保留。

2026-12-12：官方评测依赖沿原`benchmark_runtime.json`管理，`PIP_INDEX_URL`与`UV_INDEX_URL`使用`https://pypi.org/simple`；清华PyPI镜像实测403。容器复制`bin/env`时沿用该配置的`UV_INDEX_URL`。评测期间由原控制器维持`17898`转发，结束后撤除。

---

## 2. 硬件配置

| 项      | 值                                 |
| ------ | --------------------------------- |
| GPU    | 1× NVIDIA RTX A6000（49140 MiB 显存） |
| CPU    | 80 核                              |
| RAM    | 376 GiB（2026-10-30 21:18 可用约 267 GiB） |
| 磁盘 `/` | NVMe 3.5T（2026-10-30 已用约 72%，剩余约 946G） |

---

## 3. 已有服务与端口状态

|    端口 | 服务名称                             | 当前状态       | 说明 |
| ----: | ----------------------------------- | ------------- | --- |
| 11434 | Ollama GPU 网关                      | 运行中         | 对外服务入口，转发至本地回环 11435 |
| 11435 | Ollama backend                      | 运行中         | 本地回环后端 |
|  8010 | Zrald 文本服务                       | 运行中         | 基于 llama.cpp 的文本推理端点 |
|  8011 | Image API                           | 运行中         | 图像推理 API |
|  8020 | Image WebUI                         | 运行中         | 图像服务前端界面 |
|  3000 | Open WebUI                          | 运行中         | 对话前端界面 |
|  8000 | ModelRouter CPU Serving             | 运行中         | 2026-10-30 20:53:21 原命令重启，PID327621；Laya F05/epoch_01、Kev原导入适配器，重启后两模型真实前向200/fallback=false。Kev实测82.28秒仍超原60秒窗口 |

---

## 4. 服务状态核验命令

```bash
# 硬件与 GPU 状态
nvidia-smi --query-gpu=index,name,memory.total,memory.used,utilization.gpu --format=csv

# 已有服务端口响应核验
for p in 8010 8011 8020 3000 8000; do
  curl -s -o /dev/null -w ":$p %{http_code}\n" --max-time 3 http://127.0.0.1:$p/health
done

# Ollama 服务状态
curl -s http://127.0.0.1:11434/api/tags
```

---

## 5. ModelRouter V8 运行时与生成式 API 守则

### 5.1 权重隔离与路由服务规范
1. **Mac 零物理权重原则**：Laya-421M 与 Kev-4B 的模型权重始终留在 A6000 服务器（`/home/syy/路由/models/`）。Mac 本地严禁下载、加载或存储两模型的物理权重文件。
2. **REST API 远程调用**：Mac 端单 Agent 评测与本地看板通过 SSH 隧道端口转发（`http://127.0.0.1:8000`）调用 A6000 常驻的 FastAPI 双模型服务；Laya 与 Kev 必须提供真实模型前向概率输出（`fallback_used: false`）。
3. **ModelRouter GPU并行**：批次入口及原生Router不使用GPU文件锁；本轮M／J各1个Router worker并行，总Router并发2。CUDA按实际可用显存与原任务deadline处理，推理后沿原实现迁回CPU并释放自身缓存；其他项目沿用其共享GPU规则。

### 5.2 生成式 API 与模型凭证规范
1. **外部文本模型统一配置**：ModelRouter、Code Generation及后续外部文本模型调用统一读取 `~/.agent-global/外部文本模型.local.json`；`EXTERNAL_TEXT_MODEL_CONFIG`只用于指定该唯一文件的位置，不另存凭据。URL、Key、供应商池和模型绑定只在此文件维护，不能复制到项目配置或实验Run。实验配置保留模型、协议、预算等参数，图像及视频调用不属于此配置范围。私人文件不提交Git。
2. **模型直接调用**：按实验选中的精确模型ID发起请求，不替换大小写、简称或其他模型名，不把Sol/Luna/Flash转送给Qwen，不因服务失败改用另一模型。同模型供应商切换与账户绑定保留，只改变端点，不改变请求模型；请求、返回及物理后端身份分别记录。
   - 当前池Luna/GLM-5.3-Flash/Terra；GLM Colink绑定仅在统一私人config，远端SSH输入/memfd读取，不另存Key。Chat顶层reasoning_effort与thinking.enabled，三档请求接受，返回档位/物理权重未知。11-08短SSE两个客户端成功；真实工具历史High4096非流式333秒返回HTTP200，但全部输出为推理、finish=length。接入可用，不概括为渠道故障。正式请求使用Harbor剩余任务时间，取消独立180秒限制；length记INCOMPLETE_RESPONSE，旧真空流/矛盾Usage/429原记录保持。1024/4096不自动升高，不换模型或加产品自动重试。Luna Max曾返回xhigh，15登记不代表15渠道档位独立确认。只用Single-Agent及Harbor→ModelRouterMiniSweAgent→DefaultAgent；RQ3为阶段、真实子任务边界和路由粒度。AA v7及TTL/force/同批固定版本沿原链，GLM Low/High缺测；Serving/恢复权重及HY4历史保持。
   - 后续动态决策统一 Model×Native Effort，候选按组合 ID 评分并返回模型与档位，不以只选模型的 Checkpoint 或在线 B17 替代。原40条 Model-only 监督只保留为历史数据，不能改名为联合训练答案。已保存的 HY4 实验配置和结果不改写，也不作新 GLM 结果。
3. **实际用量与费用记录**：`experiments/agent_pilot/token_budget.json` 保留真实 API 消费和用量未知记录，不设累计 Token 或默认美元总额限制。真实请求与返回模型 ID 相同且 Usage 完整时，按精确请求模型参考价格记录费用；身份不符、实收及资源费缺失保持未知。旧映射和 HY4 实验原始记录与费用保留为历史，不作为新池真实模型比较。reasoning 只计一次：已计入 completion 的 reasoning 不再相加。旧 Flash 的 OpenRouter 美元参考不转用于 GLM，也不冒称 GLM 供应商实收。

### 5.3 官方 Benchmark 与评测真实性
1. **官方容器隔离与 Evaluator 闭环**：正式 Benchmark 只沿 Harbor `DefaultAgent` 与上游未修改的官方 Evaluator，在真正 Docker 隔离环境中执行并生成原始评测报告；
2. **历史记录范围**：`LOCAL_HOST_EXPERIMENTAL`、`MOCK_STRESS`及旧`pwd`/`fix-git` Mock分数仅为历史；`sandbox/canary_verifier.py`和同名shim已删除。论文只用Harbor原Evaluator真实结果。11-07 circuit-fibsqrt的10尝试、4官方零分、6无有效Reward保持。11-08新池两训练代表确定后才执行constraints-scheduling，固定Luna/Terra、GLM三档及四实体有原官方结果；该题现已观察，不作后续新盲测或训练选参。sanitize-git-repo和large-scale-text-editing的事前独立身份、所有时限/设备/网络失败及旧报告保持。

### 5.4 训练队列与无人值守保障
1. **禁止中断活跃训练**：不得向正在健康计算的 GPU 训练子进程发送终止信号；
2. **受控自然交接**：当前 Run 完成 2 个 Epoch 和固定验证并保存检查点后，由正式队列控制器自动派发下一组实验（如 F03 完训后自动接续 F06），保持 GPU 满负荷高效运转。
