# Hardik Chauhan

Final-year B.Tech student in Computer Science (AI & ML) at UPES Dehradun, graduating in 2027. I build AI systems for healthcare and other areas, and I test whether their good scores are real.

[Portfolio](https://hardik-portfolio-cyan.vercel.app) · [LinkedIn](https://www.linkedin.com/in/hardik-chauhan21/) · [LeetCode](https://leetcode.com/u/hxrdikchauhan/)

**Open to AI/ML engineer and software engineer roles.**

## Main projects

| Project | What it does | What the tests showed |
| --- | --- | --- |
| [Prior Authorization Agent](https://github.com/hardikchauhan21/prior-auth-agent) | An LLM agent finds proof in patient notes for an insurance request. Code checks each quote, and a person decides. | 33 of 40 hard synthetic cases right, against 24 for the same model with one prompt |
| [MedCite](https://github.com/hardikchauhan21/medcite) | Answers health questions from NIH, CDC and FDA pages, and checks every sentence against its source. | On 100 unseen questions: 21 correct, 19 partly correct, 3 wrong, 57 refused (graded by an AI) |
| [NeuroScan AI](https://github.com/hardikchauhan21/Neuro-Scan-Ai-) | Screens brain MRI and breast ultrasound for tumors, with an outline and a heatmap. | The first model said "tumor" on 94% of brain scans even with the tumor covered. Now it is 11% |

## Research

| Project | Main finding |
| --- | --- |
| [fed-derma](https://github.com/hardikchauhan21/fed-derma) | In a common federated skin-image benchmark, 66% of test images show a lesion that is also in training. I made a clean split and measured the methods again. |
| [FL-DermaBench](https://github.com/hardikchauhan21/FL-DermaBench) (team of four) | With very different hospitals and many slow ones, FedProx reached 0.919 AUC and FedAvg 0.862. |
| [Clinical summarization](https://github.com/hardikchauhan21/bhc-summarization) | Between three small local LLMs, the ROUGE ranking was mostly about the length of the summary. |

## More projects

- [FactLens](https://github.com/hardikchauhan21/Factlens): checks a health claim against studies on PubMed
- [AI Image Detector](https://github.com/hardikchauhan21/deepfake-detector): estimates whether a picture is AI-generated, tested on newer generators
- [Fake News Detector](https://github.com/hardikchauhan21/fake-news-detector): finds published fact checks and scores the wording of a headline
- [DocQA-RAG](https://github.com/hardikchauhan21/DocQA-RAG): asks questions about your own PDFs, with page citations

## Tools I use

Python · PyTorch · scikit-learn · Hugging Face Transformers · FastAPI · SQLite · React · Docker · GitHub Actions

The health projects are research demos and not medical devices. I built most of these projects with help from Claude, an AI assistant, and each README says so where it applies.
