RAG + Prompt Compression Research Plan

Research Question

Can prompt compression reduce the computational cost of increasing retrieval top-k while preserving answer accuracy and evidence grounding?

Hypothesis

Increasing retrieval top-k will improve evidence recall but increase input tokens and inference cost. Prompt compression will reduce this additional cost while preserving most of the answer accuracy and evidence support.

Baseline（確定）

README Step3の要件に基づき，以下2種類のBaselineを設定する．

1. **Majority Class Baseline**: 常に最頻ラベルを予測する（100件層化サンプルでは3クラスほぼ均等のため理論値 ≈ 34%）．Accuracyの下限の目安として使用する．
2. **No-Evidence Baseline (Fixed Retrieval Strategy = k0)**: Retrievalを一切行わず，Claimのみを与えてLLMに判定させる（Evidence無し）．これにより「Retrievalすること自体の効果」を切り出して測定する．Top-k=1〜10の結果はこのBaselineとの差分で評価する．

Independent Variable / 一要因ずつの原則について（確定）

README Step4は「基本的には一度に変更する主要Factorは1つ」と指示しているが，本研究のResearch Questionは「Top-kとCompressionの相互作用」そのものを問うため，意図的に2要因（Top-k: 4水準 × Compression: 2水準）のFull Factorial Designを採用する．各要因は独立してもAblation可能な形にしている：

- Top-kの単独効果 = Compression=Offに固定した際のk間比較
- Compressionの単独効果 = 各k固定時のOff/On比較
- 相互作用効果 = 上記2つの効果がkに応じてどう変化するか

Dataset

Dataset: FEVER

Sample size: 500件（固定seedでSUPPORTS/REFUTES/NOT ENOUGH INFOから層化サンプリング）

各サンプルで使用する情報:

Claim

Gold Label: SUPPORTS / REFUTES / NOT ENOUGH INFO

Gold Evidence

固定seedでサンプリングする

Dataset Documentation（README要件: 取得元/License/Target/Features/Class Labels/Split/Class Balance/Filtering）

- 取得元: Hugging Face Hub `Dzeniks/fever_3way`（原典: FEVER shared task, Thorne et al. 2018）
- License: FEVERはWikipediaテキストを含みCC BY-SA 3.0ベース．研究・教育目的での再配布・利用は許可されている（最終ReportでHFデータセットカードのLicense記載を明記する）
- Target: 3クラス分類ラベル（SUPPORTS / REFUTES / NOT ENOUGH INFO）
- Features: claim（主張文，string），evidence（gold evidence文，SUPPORTS/REFUTESのみ非空）
- Class Labels: 0=SUPPORTS, 1=REFUTES, 2=NOT ENOUGH INFO（データ実物で目視確認済み）
- Split: 本研究はvalidation split（9,999件，各クラス3,333件で均衡）のみを使用．trainは使用しない（学習を行わないため不要）．全8条件（Top-k×Compression）で同一の500件サンプルを使用し，Data Splitの一貫性を担保する
- Class Balance: 500件サンプルはSUPPORTS 167 / REFUTES 167 / NOT ENOUGH INFO 166（層化サンプリングによりほぼ均等）
- Filtering: 候補プール構築時，NOT ENOUGH INFOサンプル（evidence空文字）はディストラクタ文書プールから除外する（空文書をBM25候補にしても意味がないため）

Model / Component Choices（確定）

- LLM: Qwen2.5-0.5B-Instruct（ローカル推論，transformers経由，APIコスト無し）
- Retriever: BM25（rank_bm25 / bm25s）
- Prompt Compression: LLMLingua-2
- 検索対象コーパス: フルWikipedia（約540万文書）は使わず，Claimごとの候補プール方式を採用
  - 候補プール = gold evidenceが含まれる文書 + ランダムサンプルしたディストラクタ文書（他Claimのgold evidence文書から抽出，例: 各Claimあたり50〜100文書）
  - BM25はこの候補プール内でTop-kを検索する（Closed Retrieval Setting）
  - 理由: フルWikipediaのインデックス構築は2週間のプロジェクト規模を超える計算コストになるため

NEI (NOT ENOUGH INFO) の扱い（確定）

FEVERのNEIサンプルはgold evidenceが存在しない（注釈上，証拠なしと判定されたClaim）ため，公式FEVERスコアリングに準拠し以下のルールを適用する．

- Evidence Recall@k: SUPPORTS / REFUTESサンプルのみで計算する（NEIは分母から除外）
- Grounded Accuracy:
  - NEIの場合: Prediction == Gold Label のみで成功
  - SUPPORTS / REFUTESの場合: Prediction == Gold Label AND (少なくとも1つのgold evidence setの全文がRetrieved Evidenceに含まれる)

Experimental Flow

Claim
  ↓
Retriever
  ↓
Top-k Evidence
  ↓
Prompt Compression
  ├─ Off
  └─ On (LLMLingua-2)
  ↓
LLM
  ↓
Prediction
  ↓
Gold Label / Gold Evidence と比較

Experimental Conditions

Top-k:

1

3

5

10

Prompt Compression:

Off

On

合計:

500 samples × 4 top-k × 2 compression conditions
= 4,000 evaluations

Controlled Variables

Dataset

Retriever（BM25，Embeddingモデルは不使用）

LLM

Prompt format

Chunk size（Evidence 1文＝1候補文書として統一）

Generation parameters（greedy decoding, do_sample=False, max_new_tokens=8で固定）

Hardware

Random seed（データサンプリング: seed=42固定．LLM推論はgreedy decodingのため決定的で，Repeated-Seed Planは不要）

Implementation詳細の記録（README Step5）

本研究は事前学習済みモデル（Qwen2.5-0.5B-Instruct, BM25, LLMLingua-2）をFrozenのまま推論のみに使用し，学習（Fine-tuning）は一切行わない．そのためStep5で要求される以下の項目は該当なし（N/A）である．理由をReportに明記する．

- Loss Function: N/A（学習を行わないため）
- Optimizer / Learning Rate: N/A
- Batch Size / Epoch数: N/A
- Data Augmentation: N/A

該当する項目は以下の通り記録する．

- Framework / Version: PyTorch 2.13, transformers 5.16.1, datasets 5.0.1, rank_bm25, llmlingua（requirements.txtに記録）
- Model Architecture: Qwen2.5-0.5B-Instruct（causal decoder, 0.5B parameters）
- Preprocessing: BM25用トークナイズ（正規表現による英数字トークン化，小文字化）
- Hardware: Apple M1, 16GB RAM, MPS backend（LLM推論），CPU（LLMLingua-2圧縮）
- Runtime Constraints: GPU（CUDA）非使用，全実験をローカルMacで完結

Metrics

1. Answer Accuracy

Accuracy = Correct Predictions / All Predictions

Gold LabelとLLMのPredictionを比較する．

2. Evidence Recall@k

Gold EvidenceがTop-kのRetrieved Evidenceに含まれているかを評価する．

Evidence Recall@k = Evidence Hits / All Samples

3. Grounded Accuracy

以下の両方を満たす場合のみ成功とする．

Prediction == Gold Label
AND
Gold Evidence was retrieved

4. Input Tokens

LLMに入力する最終Promptのtoken数を計測する．

Token Reduction
= 1 - Compressed Tokens / Original Tokens

5. Latency

以下を個別に計測する．

Compression Time

LLM Inference Time

Total Time

可能ならEnergy Consumptionも追加する．

6. Classification Quality（README Step6要件: Accuracy以外に最低1つ）

3クラス分類（SUPPORTS/REFUTES/NOT ENOUGH INFO）に対して，条件（Top-k × Compression）ごとに以下を算出する．

- Macro-F1（クラス不均衡に頑健な指標として採用）
- Per-class Recall（各ラベルごとの再現率）
- Confusion Matrix（3×3，誤分類パターンの可視化用）

Error Analysis（README Step7要件: 最低5〜10件の具体例，またはクラス/失敗タイプ別の体系的分析）

- raw_results.jsonlの各レコードにclaim / gold_label / prediction / retrieved_evidence を含める（現状idのみのため追記が必要）
- 誤分類サンプル（prediction != gold_label）から最低10件を抽出し，claim・gold evidence・実際にretrieveされたevidence・LLMの予測を並べて`results/error_analysis.md`に出力する
- 失敗タイプの分類例: (a) Evidence未取得（Evidence Recallの失敗），(b) Evidence取得済みだがLLMの読解誤り，(c) 圧縮によるEvidence情報欠落，(d) NEI過剰予測／過少予測

Limitations（README Step8要件: 最低2つ）

1. **モデル規模の制約**: Qwen2.5-0.5Bは0.5Bパラメータの小型モデルであり，大規模モデル（7B以上）と比較して読解・推論精度に上限がある．結果はモデル規模に強く依存する可能性があり，大規模モデルへの一般化は保証されない．
2. **Closed Retrieval Settingの制約**: フルWikipedia（約540万文書）ではなく，Claimごとに50件規模の候補プールでBM25検索を行っている（Strategy.md「Model / Component Choices」参照）．これは公式FEVERタスクの検索設定より大幅に簡略化されており，Evidence Recallの絶対値は公式ベンチマークと直接比較できない．
3. **サンプルサイズの制約**: 評価対象は500件（各クラスほぼ均等）であり，条件あたりの分散推定には限界がある．信頼区間の報告や統計的有意性検定を併用することが望ましい．
4. **単一Seedでの評価**: LLM推論はgreedy decodingで決定的だが，データサンプリングはseed=42の単一Seedのみで行っており，サンプリング由来の分散は評価していない．

Main Evaluation Loop

for sample in dataset:
    for k in [1, 3, 5, 10]:
        retrieved = retrieve(sample["claim"], k)

        for compression in [False, True]:
            context = compress(retrieved) if compression else retrieved
            prediction = run_llm(sample["claim"], context)

            evaluate(
                prediction,
                sample["label"],
                retrieved,
                sample["gold_evidence"]
            )

Output per Sample

{
  "id": 42,
  "top_k": 5,
  "compression": true,
  "gold_label": "SUPPORTS",
  "prediction": "SUPPORTS",
  "correct": 1,
  "evidence_hit": 1,
  "grounded_correct": 1,
  "original_tokens": 1832,
  "final_tokens": 945,
  "compression_time": 0.11,
  "llm_time": 0.43,
  "total_time": 0.54
}

Final Comparison

条件ごとに以下の平均を比較する．

Top-k

Compression

Accuracy

Evidence Recall

Grounded Accuracy

Avg Tokens

Avg Latency

1

Off











1

On











3

Off











3

On











5

Off











5

On











10

Off











10

On











Repository Structure

rag-compression-project/
├── data/
├── src/
│   ├── dataset.py
│   ├── retriever.py
│   ├── compressor.py
│   ├── llm.py
│   ├── metrics.py
│   └── experiment.py
├── results/
│   ├── raw_results.jsonl
│   └── summary.csv
├── analysis/
│   └── analysis.ipynb
├── requirements.txt
└── README.md

Expected Risks（README Week1 Proposal必須項目）

- 小型LLM（0.5B）は3クラス分類でも精度が低く，Compression有無の差が統計的に有意な水準まで出ない可能性がある
- LLMLingua-2の圧縮率（デフォルト0.5）がFEVERの短い証拠文に対して過圧縮となり，情報欠落による精度低下がCompressionのコスト削減効果を上回るリスクがある
- Closed Retrieval Setting（候補プール方式）はBM25の検索難易度を実際のFEVERタスクより低く見積もっている可能性があり，Top-kの効果が過大評価されるリスクがある
- 500件×4 top-k×2 compression = 4,000回の推論実行に要する時間が，2週間のスケジュール（実装・分析・執筆を含む）を圧迫する可能性がある（パイロット実測に基づき事前に時間見積もりを行う）

AI／外部コード利用の説明（README Week2提出必須項目）

- 本プロジェクトのコード（src/配下）はClaude Code（Anthropic）を用いて対話的に設計・実装した．データセット選定（HF Hub上のFEVER派生データセットの探索），BM25/LLMLingua-2/Qwen2.5-0.5Bの結合実装，評価指標の実装をAIの支援を受けて行った．最終Reportにはこの利用実態を明記する．
- 使用した外部モデル・データセット: Qwen2.5-0.5B-Instruct（Alibaba, Hugging Face Hub），microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank（Microsoft），Dzeniks/fever_3way（Hugging Face Hub，FEVER shared task由来）

Main Goal

Top-kを増やすことでEvidence RecallとAnswer Accuracyが改善する一方で増加するInput TokensとInference Costを，Prompt Compressionによってどの程度削減できるかを検証する．