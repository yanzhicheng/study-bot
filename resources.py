# -*- coding: utf-8 -*-
"""学习资料映射：根据模块和知识点关键词，推荐具体资料链接。

资料来源：学习文档/13-学习资料链接汇总.md
"""

# 每个模块的核心资料（至少 2 条，作为兜底）
MODULE_RESOURCES = {
    "01": [
        ("3Blue1Brown 线性代数的本质", "https://www.3blue1brown.com/topics/linear-algebra"),
        ("StatQuest 统计讲解", "https://statquest.org"),
        ("NumPy 官方教程", "https://numpy.org/doc/stable/user/absolute_beginners.html"),
    ],
    "02": [
        ("Karpathy：GPT Tokenizer 详解", "https://www.youtube.com/watch?v=zduSFxRajkE"),
        ("Hugging Face LLM Course", "https://huggingface.co/learn/llm-course"),
        ("OpenAI Tokenizer 在线工具", "https://platform.openai.com/tokenizer"),
    ],
    "03": [
        ("The Illustrated Transformer", "https://jalammar.github.io/illustrated-transformer/"),
        ("Karpathy：Let's build GPT", "https://www.youtube.com/watch?v=kCc8FmEb1nY"),
        ("论文：Attention Is All You Need", "https://arxiv.org/abs/1706.03762"),
    ],
    "04": [
        ("Sentence-Transformers 官方文档", "https://www.sbert.net"),
        ("FlagEmbedding（BGE/Reranker）", "https://github.com/FlagOpen/FlagEmbedding"),
        ("MTEB 榜单", "https://huggingface.co/spaces/mteb/leaderboard"),
    ],
    "05": [
        ("Pinecone：Chunking Strategies", "https://www.pinecone.io/learn/chunking-strategies/"),
        ("LangChain Text Splitters", "https://python.langchain.com/docs/concepts/text_splitters/"),
        ("Anthropic：Contextual Retrieval", "https://www.anthropic.com/news/contextual-retrieval"),
    ],
    "06": [
        ("FAISS Wiki", "https://github.com/facebookresearch/faiss/wiki"),
        ("Pinecone：FAISS 系列", "https://www.pinecone.io/learn/series/faiss/"),
        ("论文：HNSW", "https://arxiv.org/abs/1603.09320"),
    ],
    "07": [
        ("Pinecone：Rerankers 两阶段检索", "https://www.pinecone.io/learn/series/rag/rerankers/"),
        ("Anthropic：Contextual Retrieval", "https://www.anthropic.com/news/contextual-retrieval"),
        ("论文：HyDE", "https://arxiv.org/abs/2212.10496"),
    ],
    "08": [
        ("论文：RAG 原始论文", "https://arxiv.org/abs/2005.11401"),
        ("OpenAI Prompt Engineering", "https://platform.openai.com/docs/guides/prompt-engineering"),
        ("论文：Lost in the Middle", "https://arxiv.org/abs/2307.03172"),
    ],
    "09": [
        ("Anthropic：Building Effective Agents", "https://www.anthropic.com/engineering/building-effective-agents"),
        ("MCP 官方站点", "https://modelcontextprotocol.io"),
        ("LangGraph 文档", "https://langchain-ai.github.io/langgraph/"),
    ],
    "10": [
        ("RAGAS 文档", "https://docs.ragas.io"),
        ("Hamel Husain：AI Product Needs Evals", "https://hamel.dev/blog/posts/evals/"),
        ("论文：RAGAS", "https://arxiv.org/abs/2309.15217"),
    ],
    "11": [
        ("Docker 入门", "https://docs.docker.com/get-started/"),
        ("Hugging Face TEI", "https://github.com/huggingface/text-embeddings-inference"),
        ("Langfuse 文档", "https://langfuse.com/docs"),
    ],
    "12": [
        ("FastAPI 文档", "https://fastapi.tiangolo.com"),
        ("Hugging Face PEFT（LoRA）", "https://huggingface.co/docs/peft"),
        ("pytest 文档", "https://docs.pytest.org"),
    ],
    "补债": [
        ("本目录学习文档 00-总览", "（本地）学习文档/00-总览与总学习计划.md"),
        ("学习大纲", "（本地）知识库底层与Agent开发学习大纲.md"),
    ],
    "自测": [
        ("学习大纲自测题", "（本地）知识库底层与Agent开发学习大纲.md 第12节"),
    ],
    "项目": [
        ("RAGFlow", "https://github.com/infiniflow/ragflow"),
        ("LangGraph 文档", "https://langchain-ai.github.io/langgraph/"),
        ("RAGAS 文档", "https://docs.ragas.io"),
    ],
    # ---- 新增模块 ----
    "agent_eval": [
        ("Langfuse 文档（Trace/评估）", "https://langfuse.com/docs"),
        ("LangSmith 文档", "https://docs.smith.langchain.com"),
        ("论文：LLM-as-a-Judge (MT-Bench)", "https://arxiv.org/abs/2306.05685"),
    ],
    "agent_arch": [
        ("Anthropic：Building Effective Agents", "https://www.anthropic.com/engineering/building-effective-agents"),
        ("Anthropic：Effective context engineering", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
        ("Lilian Weng：LLM Powered Autonomous Agents", "https://lilianweng.github.io/posts/2023-06-23-agent/"),
    ],
    "production": [
        ("Langfuse 文档（可观测）", "https://langfuse.com/docs"),
        ("OWASP Top 10 for LLM", "https://owasp.org/www-project-top-10-for-large-language-model-applications/"),
        ("Docker 入门", "https://docs.docker.com/get-started/"),
    ],
    "frontier": [
        ("MCP 官方站点", "https://modelcontextprotocol.io"),
        ("Hugging Face Agents Course", "https://huggingface.co/learn/agents-course"),
        ("Microsoft AI Agents for Beginners", "https://github.com/microsoft/ai-agents-for-beginners"),
    ],
    "backend": [
        ("FastAPI 文档", "https://fastapi.tiangolo.com"),
        ("Pydantic 文档", "https://docs.pydantic.dev"),
        ("pytest 文档", "https://docs.pytest.org"),
    ],
    "python": [
        ("PyTorch 官方教程", "https://pytorch.org/tutorials/"),
        ("Hugging Face Transformers 文档", "https://huggingface.co/docs/transformers/quicktour"),
        ("NumPy 官方教程", "https://numpy.org/doc/stable/user/absolute_beginners.html"),
    ],
}

# 知识点关键词 → 精准资料（命中时优先展示，最多 3 条）
TOPIC_RESOURCES = {
    "softmax": [("StatQuest：Softmax 讲解", "https://www.youtube.com/watch?v=WvZ3C7DFxd0")],
    "交叉熵": [("StatQuest：Cross Entropy", "https://www.youtube.com/watch?v=ErljscAlk1M")],
    "温度": [("StatQuest：Softmax 讲解", "https://www.youtube.com/watch?v=WvZ3C7DFxd0"), ("Wikipedia：Softmax", "https://en.wikipedia.org/wiki/Softmax_function")],
    "PCA": [("3Blue1Brown 线性代数", "https://www.3blue1brown.com/topics/linear-algebra")],
    "维度灾难": [("3Blue1Brown 线性代数", "https://www.3blue1brown.com/topics/linear-algebra")],
    "BPE": [("论文：BPE (Subword Units)", "https://arxiv.org/abs/1508.07909")],
    "WordPiece": [("Hugging Face Tokenizers 课程", "https://huggingface.co/learn/llm-course")],
    "SentencePiece": [("论文：SentencePiece", "https://arxiv.org/abs/1808.06226")],
    "jieba": [("jieba GitHub", "https://github.com/fxsjy/jieba")],
    "token": [("Karpathy：GPT Tokenizer", "https://www.youtube.com/watch?v=zduSFxRajkE")],
    "Self-Attention": [("The Illustrated Transformer", "https://jalammar.github.io/illustrated-transformer/")],
    "多头": [("论文：Attention Is All You Need", "https://arxiv.org/abs/1706.03762")],
    "RoPE": [("论文：Attention Is All You Need", "https://arxiv.org/abs/1706.03762")],
    "Prompt": [("Anthropic Prompt Engineering", "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview")],
    "CoT": [("OpenAI Prompt Engineering", "https://platform.openai.com/docs/guides/prompt-engineering")],
    "结构化输出": [("OpenAI Function Calling", "https://platform.openai.com/docs/guides/function-calling")],
    "Sentence-BERT": [("论文：Sentence-BERT", "https://arxiv.org/abs/1908.10084")],
    "对比学习": [("论文：SimCSE", "https://arxiv.org/abs/2104.08821")],
    "InfoNCE": [("论文：SimCSE", "https://arxiv.org/abs/2104.08821")],
    "Matryoshka": [("论文：MRL", "https://arxiv.org/abs/2205.13147")],
    "bge": [("FlagEmbedding GitHub", "https://github.com/FlagOpen/FlagEmbedding")],
    "E5": [("论文：E5", "https://arxiv.org/abs/2212.03533")],
    "MTEB": [("MTEB 榜单", "https://huggingface.co/spaces/mteb/leaderboard")],
    "BM25": [("rank_bm25 GitHub", "https://github.com/dorianbrown/rank_bm25")],
    "稀疏": [("论文：BGE-M3", "https://arxiv.org/abs/2402.03216")],
    "ColBERT": [("论文：ColBERT", "https://arxiv.org/abs/2004.12832")],
    "HNSW": [("论文：HNSW", "https://arxiv.org/abs/1603.09320")],
    "IVF": [("Pinecone：FAISS 系列", "https://www.pinecone.io/learn/series/faiss/")],
    "PQ": [("FAISS Wiki", "https://github.com/facebookresearch/faiss/wiki")],
    "Milvus": [("Milvus 文档", "https://milvus.io/docs")],
    "RRF": [("Pinecone：Rerankers", "https://www.pinecone.io/learn/series/rag/rerankers/")],
    "Rerank": [("Pinecone：Rerankers", "https://www.pinecone.io/learn/series/rag/rerankers/")],
    "重排": [("FlagEmbedding Reranker", "https://github.com/FlagOpen/FlagEmbedding")],
    "HyDE": [("论文：HyDE", "https://arxiv.org/abs/2212.10496")],
    "GraphRAG": [("Microsoft GraphRAG", "https://github.com/microsoft/graphrag")],
    "幻觉": [("论文：Lost in the Middle", "https://arxiv.org/abs/2307.03172")],
    "Function Calling": [("OpenAI Function Calling", "https://platform.openai.com/docs/guides/function-calling")],
    "ReAct": [("论文：ReAct", "https://arxiv.org/abs/2210.03629")],
    "LangGraph": [("LangGraph 文档", "https://langchain-ai.github.io/langgraph/")],
    "MCP": [("MCP 官方站点", "https://modelcontextprotocol.io")],
    "记忆": [("Mem0 GitHub", "https://github.com/mem0ai/mem0")],
    "多 Agent": [("Anthropic：Building Effective Agents", "https://www.anthropic.com/engineering/building-effective-agents")],
    "RAGAS": [("RAGAS 文档", "https://docs.ragas.io")],
    "评估": [("Hamel Husain：AI Product Needs Evals", "https://hamel.dev/blog/posts/evals/")],
    "黄金": [("RAGAS 文档", "https://docs.ragas.io")],
    "Docker": [("Docker 入门", "https://docs.docker.com/get-started/")],
    "FastAPI": [("FastAPI 文档", "https://fastapi.tiangolo.com")],
    "LoRA": [("Hugging Face PEFT", "https://huggingface.co/docs/peft")],
    "Text2SQL": [("LlamaIndex 文档", "https://docs.llamaindex.ai")],
    "pytest": [("pytest 文档", "https://docs.pytest.org")],
    "切片": [("LangChain Text Splitters", "https://python.langchain.com/docs/concepts/text_splitters/")],
    "切分": [("Pinecone：Chunking Strategies", "https://www.pinecone.io/learn/chunking-strategies/")],
    "解析": [("MinerU GitHub", "https://github.com/opendatalab/MinerU")],
    # ---- 数学 / NLP / Transformer 补充 ----
    "线性代数": [("3Blue1Brown 线性代数", "https://www.3blue1brown.com/topics/linear-algebra")],
    "Encoder": [("The Illustrated BERT", "https://jalammar.github.io/illustrated-bert/"), ("论文：BERT", "https://arxiv.org/abs/1810.04805")],
    "Decoder": [("The Illustrated GPT-2", "https://jalammar.github.io/illustrated-gpt2/"), ("论文：GPT-3", "https://arxiv.org/abs/2005.14165")],
    "LLM": [("Karpathy：Intro to LLMs", "https://www.youtube.com/watch?v=zjkBMFhNj_g")],
    # ---- Embedding 补充 ----
    "Embedding 是什么": [("Sentence-Transformers 文档", "https://www.sbert.net"), ("论文：DPR", "https://arxiv.org/abs/2004.04906")],
    "批内负样本": [("论文：SimCSE", "https://arxiv.org/abs/2104.08821")],
    "难负例": [("论文：DPR", "https://arxiv.org/abs/2004.04906"), ("FlagEmbedding", "https://github.com/FlagOpen/FlagEmbedding")],
    "知识蒸馏": [("论文：MRL", "https://arxiv.org/abs/2205.13147")],
    "维度": [("Sentence-Transformers 文档", "https://www.sbert.net")],
    "最大输入长度": [("Sentence-Transformers 文档", "https://www.sbert.net")],
    "非对称检索": [("论文：E5", "https://arxiv.org/abs/2212.03533"), ("FlagEmbedding", "https://github.com/FlagOpen/FlagEmbedding")],
    "多语言": [("论文：BGE-M3", "https://arxiv.org/abs/2402.03216")],
    "同模型": [("Sentence-Transformers 文档", "https://www.sbert.net")],
    "稠密": [("论文：DPR", "https://arxiv.org/abs/2004.04906")],
    "否定": [("Sentence-Transformers 文档", "https://www.sbert.net")],
    "数字句": [("Sentence-Transformers 文档", "https://www.sbert.net")],
    "小样本评测": [("MTEB 榜单", "https://huggingface.co/spaces/mteb/leaderboard")],
    "模型对比": [("MTEB 榜单", "https://huggingface.co/spaces/mteb/leaderboard")],
    # ---- 向量检索补充 ----
    "ANN": [("Pinecone：FAISS 系列", "https://www.pinecone.io/learn/series/faiss/")],
    "Flat": [("FAISS Wiki", "https://github.com/facebookresearch/faiss/wiki")],
    "Collection": [("Milvus 文档", "https://milvus.io/docs")],
    "元数据过滤": [("Milvus 文档", "https://milvus.io/docs"), ("Qdrant 文档", "https://qdrant.tech/documentation/")],
    "权限过滤": [("Milvus 文档", "https://milvus.io/docs")],
    "数据维护": [("Milvus 文档", "https://milvus.io/docs")],
    # ---- 检索优化补充 ----
    "倒排索引": [("rank_bm25 GitHub", "https://github.com/dorianbrown/rank_bm25")],
    "混合检索": [("Pinecone：Rerankers", "https://www.pinecone.io/learn/series/rag/rerankers/"), ("Anthropic：Contextual Retrieval", "https://www.anthropic.com/news/contextual-retrieval")],
    # ---- Agent 补充 ----
    "终止条件": [("Anthropic：Building Effective Agents", "https://www.anthropic.com/engineering/building-effective-agents")],
    "错误重试": [("Anthropic：Building Effective Agents", "https://www.anthropic.com/engineering/building-effective-agents")],
    "多工具": [("OpenAI Function Calling", "https://platform.openai.com/docs/guides/function-calling")],
    "传统 RAG": [("论文：Self-RAG", "https://arxiv.org/abs/2310.11511")],
    "知识库即工具": [("MCP 官方站点", "https://modelcontextprotocol.io")],
    "Self-RAG": [("论文：Self-RAG", "https://arxiv.org/abs/2310.11511")],
    "CRAG": [("论文：CRAG", "https://arxiv.org/abs/2401.15884")],
    "Adaptive RAG": [("论文：Self-RAG", "https://arxiv.org/abs/2310.11511")],
    # ---- 工程化补充 ----
    "数据管道": [("Docker 入门", "https://docs.docker.com/get-started/")],
    "缓存": [("Langfuse 文档", "https://langfuse.com/docs")],
    "可观测": [("Langfuse 文档", "https://langfuse.com/docs"), ("LangSmith 文档", "https://docs.smith.langchain.com")],
    "日志脱敏": [("OWASP Top 10 for LLM", "https://owasp.org/www-project-top-10-for-large-language-model-applications/")],
    "权限合规": [("OWASP Top 10 for LLM", "https://owasp.org/www-project-top-10-for-large-language-model-applications/")],
    "Pydantic": [("Pydantic 文档", "https://docs.pydantic.dev")],
    "异步并发": [("Python asyncio 文档", "https://docs.python.org/3/library/asyncio.html")],
    "依赖管理": [("FastAPI 文档", "https://fastapi.tiangolo.com")],
    "安全": [("OWASP Top 10 for LLM", "https://owasp.org/www-project-top-10-for-large-language-model-applications/")],
    # ---- 模块 14（Python 生态与深度学习库）补充 ----
    "Python 进阶": [("Python 官方教程", "https://docs.python.org/3/tutorial/"), ("Python asyncio 文档", "https://docs.python.org/3/library/asyncio.html")],
    "NumPy": [("NumPy 官方教程", "https://numpy.org/doc/stable/user/absolute_beginners.html")],
    "pandas": [("pandas 官方入门", "https://pandas.pydata.org/docs/user_guide/10min.html")],
    "matplotlib": [("matplotlib 官方教程", "https://matplotlib.org/stable/tutorials/index.html")],
    "PyTorch 张量": [("PyTorch Autograd 教程", "https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html")],
    "Autograd": [("PyTorch Autograd 教程", "https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html")],
    "nn.Module": [("PyTorch 训练循环教程", "https://pytorch.org/tutorials/beginner/basics/optimization_tutorial.html")],
    "transformers": [("Transformers 快速上手", "https://huggingface.co/docs/transformers/quicktour"), ("Sentence-Transformers 文档", "https://www.sbert.net")],
    "14 模块": [("学习文档：14-Python生态与深度学习库", "（本地）学习文档/14-Python生态与深度学习库.md")],
}


def _get_module_key(module_name):
    """从模块名提取资料分组 key。"""
    import re
    # 去掉【新增】等前缀后再匹配编号
    cleaned = re.sub(r"^【[^】]*】", "", module_name)
    # 新增模块按内容关键词归类
    if "Agent 评估" in module_name or "轨迹" in module_name:
        return "agent_eval"
    if "系统架构" in module_name:
        return "agent_arch"
    if "生产化" in module_name or "成本" in module_name:
        return "production"
    if "前沿" in module_name:
        return "frontier"
    if "后端工程" in module_name:
        return "backend"
    if "Python 生态" in module_name or "深度学习库" in module_name:
        return "python"
    m = re.match(r"^(\d+)", cleaned)
    if m:
        return m.group(1)
    if "补债" in module_name:
        return "补债"
    if "自测" in module_name or "复习" in module_name or "验收" in module_name:
        return "自测"
    if "项目" in module_name:
        return "项目"
    return "01"


def get_resources(task):
    """根据任务返回推荐资料列表 [(名称, 链接), ...]，最多 4 条。

    匹配策略：
    1. 先看 learn（当日主题，最精准），再看 understand，关键词越长越优先
    2. 精准资料最多 2 条，避免堆砌
    3. 剩余用模块核心资料补足
    """
    results = []
    seen = set()

    # 1. 精准匹配：按关键词长度降序（长词更具体，优先命中）
    learn = task["learn"]
    understand = task["understand"]
    matched_keywords = sorted(
        TOPIC_RESOURCES.items(),
        key=lambda kv: len(kv[0]),
        reverse=True,
    )
    for keyword, resources in matched_keywords:
        # 优先在 learn 里匹配，其次 understand
        if keyword in learn or keyword in understand:
            for name, url in resources:
                if url not in seen:
                    results.append((name, url))
                    seen.add(url)
            if len(results) >= 2:   # 精准资料最多 2 条
                break

    # 2. 模块核心资料补足到 4 条
    module_key = _get_module_key(task["module"])
    for name, url in MODULE_RESOURCES.get(module_key, MODULE_RESOURCES["01"]):
        if url not in seen and len(results) < 4:
            results.append((name, url))
            seen.add(url)

    return results[:4]


if __name__ == "__main__":
    from plan_data import get_task
    for d in [1, 12, 45, 100, 200]:
        t = get_task(d)
        print(f"\nDay {d}: {t['learn']}")
        for name, url in get_resources(t):
            print(f"  - {name}: {url}")
