<a href="https://oelbourki.com/?utm_source=github">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/banner-phone.svg" />
    <img src="assets/banner.svg" width="100%" alt="Otmane El Bourki, AI Engineer at ALTEN. 3× LLM throughput at 47% lower cost with vLLM at Tetricks, a hospitality startup. Client reports cut from 4 hours to 30 minutes with a 6-agent platform at Impactera, a finance consultancy." />
  </picture>
</a>

I build retrieval, agents and inference for language models, and take them from first prototype to daily use. I care about what happens under the model as much as what comes out of it: how the text was split, how the GPU is used, and how you know the answer is right.

<a href="https://oelbourki.com/?utm_source=github"><img src="assets/button-portfolio.svg" height="40" alt="Portfolio" /></a>
<a href="https://www.linkedin.com/in/oelbourki"><img src="assets/button-linkedin.svg" height="40" alt="LinkedIn" /></a>
<a href="mailto:otmane.elbourki@gmail.com"><img src="assets/button-email.svg" height="40" alt="Email" /></a>

## In production

| Result | How |
|---|---|
| **3× LLM throughput, 47% lower cost**<br><sub>Tetricks, hospitality startup</sub> | Built the vLLM serving stack with AWQ/GPTQ quantized models and dynamic batching. Compared with the baseline serving setup. |
| **Client reports: 4 hours to 30 minutes**<br><sub>Impactera, ESG and finance consultancy</sub> | Mapped the work with the consultants, then built a LangGraph platform where a supervisor directs 6 agents: they read documents, query data, research the web and draft the report. |

## Open source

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

| Project | What it does |
|---|---|
| **[codibox](https://github.com/oelbourki/codibox)** <br> [![PyPI](https://img.shields.io/pypi/v/codibox?label=PyPI&color=0297de)](https://pypi.org/project/codibox/) | Runs Python written by an LLM in a Docker sandbox with no network access, and returns the charts and files. |
| **[Matrix](https://github.com/oelbourki/matrix)** | Linear algebra from scratch: in plain Python to understand it, and in CUDA to run it on a GPU. |
| **[GitOps on Kubernetes](https://github.com/oelbourki/Inception-of-Things)** | Push to Git, and Argo CD updates the cluster. From an empty virtual machine to a self-hosted GitLab. |

## Writing

- **[GraphRAG in production](https://oelbourki.com/writing/graphrag-production/?utm_source=github)**: hybrid retrieval that auditors can trust
- **[Multi-agent orchestration with LangGraph](https://oelbourki.com/writing/multi-agent-orchestration/?utm_source=github)**: patterns that survive production

## Tools I use most

**RAG and agents** &nbsp; LangGraph · GraphRAG · Neo4j · pgvector · Qdrant · MCP<br>
**Models and inference** &nbsp; vLLM · AWQ/GPTQ · LoRA fine-tuning · PyTorch<br>
**Evaluation** &nbsp; RAG evaluation · LLM-as-judge · LangSmith<br>
**Production** &nbsp; Python · FastAPI · Docker · Kubernetes · Azure · GCP

## Community

I founded [1337 AI](https://github.com/1337-Artificial-Intelligence), a student AI community that grew to 300+ members, and mentored at the ThinkAI and HackAI hackathons.

I'm always glad to talk with teams working on production LLM systems, especially around Paris.

<sub>The banner is generated with Python: <a href="banner/generate.py">see how</a>.</sub>
