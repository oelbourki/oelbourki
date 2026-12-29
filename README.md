<a href="https://oelbourki.com/?utm_source=github">
  <img src="assets/banner.png" alt="Otmane El Bourki, AI Engineer: RAG, agents and inference. 3× LLM throughput at 47% lower cost for a hospitality startup. Client reports in 30 minutes, not half a day, at a finance consultancy." />
</a>

I build retrieval, agents and inference for language models, and take them from first prototype to daily use. Now building AI tools at ALTEN, after shipping in finance and hospitality.

**[Portfolio](https://oelbourki.com/?utm_source=github)** &nbsp;·&nbsp; **[LinkedIn](https://www.linkedin.com/in/oelbourki)** &nbsp;·&nbsp; **[Email](mailto:otmane.elbourki@gmail.com)**

## Results in production

- **3× LLM throughput at 47% lower serving cost.** At Tetricks, a hospitality startup, I built the vLLM serving stack with quantized models (AWQ/GPTQ) and dynamic batching. Both figures compare it with the baseline serving setup.
- **Client reports in 30 minutes, not half a day.** At Impactera, an ESG and finance consultancy, I built a team of AI agents that gathers the data, reads the documents and drafts the report for the consultants.

## Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/oelbourki/AgenticDataAnalyst"><img src="assets/data-analyst.png" alt="A chart of customer ages made by the agent" /></a>
      <h3><a href="https://github.com/oelbourki/AgenticDataAnalyst">Agentic Data Analyst</a></h3>
      Ask a question about a CSV file. The agent writes the Python, runs it, repairs its own errors and shows you the chart.
      <br /><br /><sub>LangGraph · Gemini · Streamlit</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/oelbourki/Real-Estate-AI-Deep-Agents"><img src="assets/real-estate.png" alt="The agent comparing two investment properties" /></a>
      <h3><a href="https://github.com/oelbourki/Real-Estate-AI-Deep-Agents">Real Estate AI Deep Agents</a></h3>
      Six specialist agents search listings, study the neighbourhood and calculate the return. The maths is done in tested Python, never by the model.
      <br /><br /><sub>LangGraph · DeepAgents · FastAPI</sub>
    </td>
  </tr>
</table>

- **[codibox](https://github.com/oelbourki/codibox)**: runs Python written by an LLM in a Docker sandbox with no network access, and returns the charts and files. `pip install codibox`
- **[Matrix](https://github.com/oelbourki/matrix)**: linear algebra from scratch, in plain Python and in CUDA for the GPU.
- **[GitOps on Kubernetes](https://github.com/oelbourki/Inception-of-Things)**: push to Git, and Argo CD updates the cluster.

## Writing

- [GraphRAG in production: hybrid retrieval that auditors can trust](https://oelbourki.com/writing/graphrag-production/?utm_source=github)
- [Multi-agent orchestration with LangGraph: patterns that survive production](https://oelbourki.com/writing/multi-agent-orchestration/?utm_source=github)

## Tools I use most

- **RAG and agents:** LangGraph, GraphRAG, Neo4j, pgvector, Qdrant, MCP
- **Models and inference:** vLLM, AWQ/GPTQ, LoRA fine-tuning, PyTorch
- **Evaluation:** RAG evaluation, LLM-as-judge, LangSmith
- **Production:** Python, FastAPI, Docker, Kubernetes, Azure, GCP

## Community

I founded [1337 AI](https://github.com/1337-Artificial-Intelligence), a student AI community that grew to 300+ members, and mentored at the ThinkAI and HackAI hackathons.

I'm always glad to talk with teams working on production LLM systems, especially around Paris.
