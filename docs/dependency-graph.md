# 生态系统依赖图

```mermaid
graph TD
    subgraph 纪律层
        G0[garden-stage-gate<br/>预注册 + 数据纪律]
        J5[garden-fcf<br/>可证伪声明格式]
    end

    subgraph 基础设施层
        H9[garden-null-registry<br/>null 登记]
        H10[garden-gatekeeper<br/>五维验收]
        K4[garden-meta-audit<br/>元审计]
        IDX[garden-index<br/>目录]
        PIPE[garden-pipeline<br/>流水线]
    end

    subgraph 硬件研究层
        G1[garden-enclosure<br/>封装样机]
        G2[garden-vo2<br/>VO₂ 动态开关]
        G3[garden-memristor<br/>忆阻器突触]
        G4[garden-nv-char<br/>NV 表征]
    end

    subgraph 领域推广层
        H1[garden-entropy-protocol<br/>熵源评估]
        H2[garden-benchmark<br/>仿真基准集]
        I1[garden-matfalsify<br/>材料证伪]
        I2[garden-claimcheck<br/>引文核对]
        I6[garden-sindy-null<br/>SINDy 对照]
        J1[garden-medfalsify<br/>医学证伪]
        J2[garden-forecast-null<br/>预测基线]
        J3[garden-leakcheck<br/>泄露检查]
        J4[garden-baserate<br/>基率检查]
        K1[garden-opt-baseline<br/>优化对照]
        K2[garden-contamination<br/>评测污染]
        K3[garden-sim2real<br/>差距量化]
        M3[garden-xai-falsify<br/>XAI 证伪]
    end

    subgraph 配套仓
        RI[ria-instruments<br/>复算脚本]
        ES[evidence-schema<br/>单一事实源]
        SCB[sylva-compile-baseline<br/>编译基线]
        CASES[garden-cases<br/>教学案例]
    end

    %% 纪律层 → 基础设施层
    G0 --> J5
    G0 --> H9
    G0 --> H10
    J5 --> H9
    J5 --> H10
    PIPE --> J5
    PIPE --> H9
    PIPE --> H10

    %% 基础设施层 → 硬件研究层
    G0 -.-> G1
    G0 -.-> G2
    G0 -.-> G3
    G0 -.-> G4

    %% 硬件研究层内部
    G2 --> G3
    G2 --> G4
    G3 --> G4

    %% 领域推广层 → 基础设施层
    I1 --> H9
    I6 --> H9
    J1 --> H9
    J2 --> H9
    J3 --> H10
    J4 --> H10
    K3 --> H10

    %% 领域推广层 → 硬件研究层
    H1 -.-> G2
    H1 -.-> G3
    H2 -.-> G3
    I1 -.-> G3

    %% 审计
    K4 -.-> G0
    K4 -.-> H9
    K4 -.-> J5
    K4 -.-> IDX

    %% 配套仓
    RI -.-> ES
    RI -.-> K4
    SCB -.-> K4
    CASES -.-> K4
```

## 读法

- **实线（→）**：数据/判据/结果流动（消费方 ← 提供方）
- **虚线（-.->）**：规范/模板/审计关系
- **层级**：纪律层 → 基础设施层 → 研究层 → 领域推广层
