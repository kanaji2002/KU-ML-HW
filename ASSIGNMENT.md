# 2週間 Term Project：小規模なDeep Learning研究

**科目：** 01204563 Advanced Machine Learning
**担当教員：** Punpiti Piamsa-nga
**期間：** 2週間

## 1．プロジェクトの目的

この課題では，小規模なDeep Learning研究を行います．

単純に「最も高いAccuracyを出す」ことが目的ではありません．以下の研究プロセスを実施することが重要です．

* 明確で検証可能なResearch Questionを設定する
* 比較可能な実験を設計する
* 実験結果を収集・分析する
* 得られた結果から何が言えるのか，何が言えないのかを考察する

モデルを1つだけ学習させてAccuracyを1つ報告するだけでは不十分です．

## 2．研究テーマ

以下の5つのTrackから1つを選択します．

### Track A — Architecture and Representation

モデル構造や表現方法の違いを研究します．

例：

* CNNはMLPより画像分類に有効か？
* モデルのDepthやWidthを増加させると性能や学習過程はどう変化するか？
* Raw Pixelと学習されたHidden Representationではどちらが有効か？

実験例：

* Baseline：MLPまたはLogistic Regression
* 比較モデル：CNN
* 評価：Learning Curve，Test Metric，誤分類例

### Track B — Optimization and Training Behavior

学習方法の違いを研究します．

例：

* Learning Rateは収束速度や安定性にどう影響するか？
* Batch Sizeは固定されたTraining Budgetのもとで学習にどう影響するか？
* Activation Functionによって学習過程は変化するか？

ArchitectureとDatasetを固定し，1つのTraining Factorだけを変更して比較します．

### Track C — Regularization and Generalization

過学習や汎化性能について研究します．

例：

* DropoutはOverfittingを軽減するか？
* Weight DecayはValidation Performanceを改善するか？
* Model CapacityはTrain–Validation Gapにどう影響するか？

Training CurveとValidation Curveを比較します．

### Track D — Image Classification Workflow

CNNを利用した画像分類を研究します．

例：

* Fashion-MNISTにはどの程度のCNN構造が必要か？
* Data Augmentationは性能を改善するか？
* CNNはどのような画像を誤分類するのか？

Simple CNNをBaselineとして，ArchitectureまたはData Processingの1要素を変更して比較します．

### Track E — Evidence-Grounded Deep Learning / LLM Workflow

RetrievalやLLMを利用した小規模な研究を行います．

例：

* Retrievalによって回答のEvidence Supportは改善するか？
* Retrieval後もどのようなClaimがUnsupportedになるか？
* Chunk SizeやRetrieval Top-kはEvidence Qualityにどう影響するか？

高価なAPIや検証不可能なLive Serviceには依存せず，再現可能な実験にする必要があります．

## 3．推奨Dataset

以下のDatasetが推奨されています．

| Dataset                        | 主な用途                                   | 難易度 |
| ------------------------------ | -------------------------------------- | --- |
| Fashion-MNIST                  | MLP vs CNN，Architecture，Regularization | 低〜中 |
| MNIST                          | CNN Structure，Representation           | 低   |
| Seeds Dataset                  | MLP vs Classical Baseline              | 低   |
| Cats vs Dogs                   | CNN，Error Analysis                     | 中〜高 |
| CIFAR-10                       | CNN Architecture                       | 中〜高 |
| Fixed Text/Evidence Collection | Retrieval / LLM                        | 中   |

Datasetについて以下を明確にします．

* Datasetの取得元
* 利用License・Permission
* Target
* Features
* Class Labels
* Train / Validation / Test Split
* Class Balance
* Filteringの有無

比較するモデルでは，可能な限り同じData Splitを使用します．

## 4．研究プロセス

### Step 1 — Research Question

検証可能なResearch Questionを1つ設定します．

弱い例：

> CNNでFashion-MNISTを分類できるか？

より良い例：

> 2つ目のConvolutional Blockを追加すると，固定されたTraining Budgetのもとで，追加Parameter数に見合うだけValidation Accuracyが改善するか？

### Step 2 — Hypothesis

実験前に予想とその理由を設定します．

例：

> CNNはLocal Filterによって画像のSpatial Structureを保持し，同じParameterを異なる画像位置で再利用できるため，Fashion-MNISTではMLPより高い性能を示すと予想する．

### Step 3 — Baseline

比較対象となるBaselineを設定します．

候補：

* Majority Class
* Logistic Regression
* Small MLP
* Simple CNN
* Fixed Retrieval Strategy

なぜそのBaselineが適切なのかも説明します．

### Step 4 — Experimental Design

以下を事前に決定します．

* Independent Variable
* Dependent Metrics
* Controlled Variables
* Training Budget
* Random SeedまたはRepeated-Seed Plan
* Final Modelの選択ルール

基本的には**一度に変更する主要Factorは1つ**にします．

### Step 5 — Implementation

以下を記録します．

* Framework / Version
* Model Architecture
* Activation Function
* Loss Function
* Optimizer
* Learning Rate
* Batch Size
* Epoch数
* Preprocessing
* Data Augmentation
* Hardware / Runtime Constraints

### Step 6 — Evaluation

Classificationの場合，Accuracyに加えて以下のうち最低1つを使用します．

* Macro-F1
* Per-class Recall
* Confusion Matrix

また，Learning CurveなどのTraining Traceも必要です．

### Step 7 — Error Analysis

誤分類やFailure Caseを分析します．

最低5〜10件程度の具体例，またはClass・Failure Typeごとの体系的な分析を行います．

### Step 8 — Limitations

最低2つのLimitationについて考察します．

例：

* Datasetが小さい
* Datasetに偏りがある
* Data Leakageの可能性
* 実験結果が不安定
* Classごとの性能差
* Baselineが弱い
* Compute Resourceの制限
* Metricが適切でない可能性
* Dataset外へのGeneralizationが保証できない

### Step 9 — Conclusion

Research Questionに直接回答します．

実験結果から，

* Hypothesisを支持する
* Hypothesisを弱める
* 判断するにはEvidenceが不足している

のいずれなのかを明確にします．

## 5．スケジュール

### Week 1 — Proposal

1ページのProposalを提出します．

内容：

* Selected Track
* Research Question
* Hypothesis
* Dataset / Data Split
* Baseline
* Proposed Comparison
* Metrics
* Expected Risks
* Experiment Table

### Week 2 — Final Submission

以下を提出します．

* 4〜6ページのResearch-style Report
* 再現可能なNotebookまたはCode Repository
* Figure / Table
* 実行方法を説明するREADME
* AIまたは外部コードを利用した場合の説明

## 6．Report構成

最終Reportは以下の構成にします．

1. Title and Abstract
2. Introduction
3. Related Concept
4. Dataset and Preprocessing
5. Methods
6. Results
7. Error Analysis
8. Discussion
9. Limitations and Responsible-Use Considerations
10. Conclusion
11. References
12. Appendix

## 7．Reproducibility

他の学生が実験を再現できるように，以下を記載します．

* Data Source / Access方法
* Environment / Framework Version
* Random SeedまたはSeed List
* Model Configuration
* Training CommandまたはNotebook実行順序
* Output Location
* Metric Definitions
* Main Resultを再現するためのCode

## 8．評価基準

| 評価項目                                    |     点数 |
| --------------------------------------- | -----: |
| Research Question / Hypothesis          |      4 |
| Dataset / Split / Preprocessing         |      4 |
| Baseline / Conceptual Justification     |      4 |
| Experimental Design / Control Variables |      6 |
| Implementation / Reproducibility        |      3 |
| Results / Metrics / Learning Curves     |      4 |
| Error Analysis / Limitations            |      3 |
| Discussion / Evidence-based Conclusion  |      2 |
| **合計**                                  | **30** |

課題を長くすることよりも，**明確なResearch Question，Controlled Experiment，再現性，Evidenceに基づくConclusion**が重視されます．
