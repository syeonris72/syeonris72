## 장수연 (syeonris72)

> 데이터와 모델부터 풀스택까지, AI 기반 앱과 웹 서비스를 만들고 있습니다.
> 
> 요즘은 [**paljapick**](https://github.com/champ-py-bigdata/paljapick)을 멀티 에이전트와 RAG 챗봇으로, [**sleep_detector**](https://github.com/kwu-kdt-ai/sleep_detector)를 Oracle 서버와 웹 시연판으로 혼자 고도화하고, [**한국어 RAG 구조 기여도 연구**](https://github.com/syeonris72/ko-rag-lift)를 진행하고 있습니다.

---

## 🩵 Introduce

데이터 수집과 전처리, 모델 학습, 그리고 백엔드와 앱을 통한 서비스까지 AI 서비스의 전 과정을 다루고 있습니다.

- LLM 에이전트 & RAG
- ML 모델 서빙
- 데이터 기반 서비스

---

## 🩷 Projects

🔗 [K-디지털 트레이닝 과정 프로젝트](https://kwu-kdt-ai.github.io)

| 프로젝트 | 설명 | 역할 | 기술 |
|---|---|---|---|
| [**paljapick**](https://github.com/champ-py-bigdata/paljapick)<br>[배포 ↗](https://paljapick.onrender.com) | 주제별 고민을 만세력 계산 엔진과 명리 RAG와 멀티 에이전트로 풀어내는 사주 상담 챗봇 | 팀: 팀원 (4인 · 팀장 [김도환](https://github.com/y5dmc-3x7tf))<br>1인 고도화: 만세력 엔진 · 명리 지식 문서 · RAG · 에이전트 그래프 · 스트리밍 · 평가 | <img src="https://img.shields.io/badge/Django-9CC3EC?style=flat-square&logo=django&logoColor=white" alt="Django" /> <img src="https://img.shields.io/badge/PostgreSQL-F2B5D4?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" /> <img src="https://img.shields.io/badge/LangGraph-C3AEEF?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph" /> <img src="https://img.shields.io/badge/OpenAI-9CC3EC?style=flat-square" alt="OpenAI" /> <img src="https://img.shields.io/badge/Docker-F2B5D4?style=flat-square&logo=docker&logoColor=white" alt="Docker" /> |
| [**sleep_detector**](https://github.com/kwu-kdt-ai/sleep_detector)<br>[배포 ↗](https://sleep-detector.168-110-15-196.sslip.io) · [웹 시연판 ↗](https://kwu-kdt-ai.github.io/sleep_detector/app/) | 스마트폰 · 서버 AI 졸음 판정과 경고 · 휴게 안내 · 관리자 관제를 지원하는 운전자 안전 서비스 | 팀: EDA · CNN 학습 · LLM · RAG 규정 챗봇 · 음성 퀴즈 · 졸음쉼터 지도<br>1인 고도화: Oracle 서버 이전 · 웹 시연판 · 자동 검사 | <img src="https://img.shields.io/badge/Flutter-9CC3EC?style=flat-square&logo=flutter&logoColor=white" alt="Flutter" /> <img src="https://img.shields.io/badge/FastAPI-F2B5D4?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" /> <img src="https://img.shields.io/badge/PyTorch-C3AEEF?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" /> <img src="https://img.shields.io/badge/MediaPipe-9CC3EC?style=flat-square&logo=mediapipe&logoColor=white" alt="MediaPipe" /> <img src="https://img.shields.io/badge/LangChain-F2B5D4?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" /> |
| [**seoul_bike**](https://github.com/kwu-kdt-ai/seoul_bike)<br>[배포 ↗](https://seoul-bike.168-110-15-196.sslip.io) | 서울시 따릉이 수요 예측 모델과 회원 · 기사 · 관리자 맞춤형 재배치 지원 웹 서비스 | 팀장: 데이터 수집 · ML 모델링 · FastAPI 백엔드 · 모델 서빙 · 배포 | <img src="https://img.shields.io/badge/FastAPI-9CC3EC?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" /> <img src="https://img.shields.io/badge/MySQL-F2B5D4?style=flat-square&logo=mysql&logoColor=white" alt="MySQL" /> <img src="https://img.shields.io/badge/XGBoost-C3AEEF?style=flat-square" alt="XGBoost" /> <img src="https://img.shields.io/badge/LightGBM-9CC3EC?style=flat-square" alt="LightGBM" /> <img src="https://img.shields.io/badge/MLflow-F2B5D4?style=flat-square&logo=mlflow&logoColor=white" alt="MLflow" /> |

---

## 🩵 Research

### **[한국어 RAG 구조 기여도 연구](https://github.com/syeonris72/ko-rag-lift)**

> 한국어 문서 QA에서 RAG와 멀티 에이전트 구조가 정확도에 얼마나 기여하는지(lift)를 측정하는 개인 연구입니다.
>
> 현재 실험 실행기 · 채점 구현을 마치고 1차 파일럿 실행을 준비하고 있습니다.

🔗 [한국어 RAG 구조 기여도 연구 기록 | Velog](https://velog.io/@syeonris72/series/ko-rag-lift)

|  | 내용 |
|---|---|
| **비교 구조** | 근거 없는 답변(S0) · 기본 RAG(S1) · 에이전틱 RAG(S2) · 멀티 에이전트 RAG(S3) · 토큰 예산을 맞춘 변형(S1-B · S2-B) |
| **근거 잡음 조건** | 정답 근거만(N0) · 실제 검색 상위 8개(N1) · 방해 조각 추가(N2) |
| **측정** | `lift = Acc(구조) − Acc(S1)`, 같은 모델 · 같은 잡음 조건에서 문항 bootstrap 95% 신뢰구간 |
| **모델** | Qwen3 14B · Qwen3 32B · Gemma 3 12B (OpenRouter) |
| **데이터** | KCL MCQA(1차 파일럿), Allganize RAG-Evaluation-Dataset-KO(2차 파일럿 예정) |
| **기술** | <img src="https://img.shields.io/badge/Python-9CC3EC?style=flat-square&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/OpenRouter-C3AEEF?style=flat-square&logo=openrouter&logoColor=white" alt="OpenRouter" /> <img src="https://img.shields.io/badge/Hugging%20Face-C3AEEF?style=flat-square&logo=huggingface&logoColor=white" alt="Hugging Face" /> <img src="https://img.shields.io/badge/Sentence%20Transformers-9CC3EC?style=flat-square" alt="Sentence Transformers" /> <img src="https://img.shields.io/badge/FAISS-F2B5D4?style=flat-square" alt="FAISS" /> <img src="https://img.shields.io/badge/Pandas-C3AEEF?style=flat-square&logo=pandas&logoColor=white" alt="Pandas" /> <img src="https://img.shields.io/badge/SciPy-9CC3EC?style=flat-square&logo=scipy&logoColor=white" alt="SciPy" /> |

---

## 🩷 Tech Stack

| 분야 | 기술 |
|---|---|
| **언어** | <img src="https://img.shields.io/badge/Python-9CC3EC?style=flat-square&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/JavaScript-F2B5D4?style=flat-square&logo=javascript&logoColor=white" alt="JavaScript" /> <img src="https://img.shields.io/badge/Dart-C3AEEF?style=flat-square&logo=dart&logoColor=white" alt="Dart" /> <img src="https://img.shields.io/badge/HTML5-9CC3EC?style=flat-square&logo=html5&logoColor=white" alt="HTML5" /> <img src="https://img.shields.io/badge/CSS-F2B5D4?style=flat-square&logo=css&logoColor=white" alt="CSS" /> |
| **AI · 머신러닝** | <img src="https://img.shields.io/badge/PyTorch-C3AEEF?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" /> <img src="https://img.shields.io/badge/scikit--learn-9CC3EC?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" /> <img src="https://img.shields.io/badge/XGBoost-F2B5D4?style=flat-square&logoColor=white" alt="XGBoost" /> <img src="https://img.shields.io/badge/LightGBM-C3AEEF?style=flat-square&logoColor=white" alt="LightGBM" /> <img src="https://img.shields.io/badge/Optuna-9CC3EC?style=flat-square&logoColor=white" alt="Optuna" /> <img src="https://img.shields.io/badge/MLflow-F2B5D4?style=flat-square&logo=mlflow&logoColor=white" alt="MLflow" /> <img src="https://img.shields.io/badge/OpenCV-C3AEEF?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV" /> <img src="https://img.shields.io/badge/MediaPipe-9CC3EC?style=flat-square&logo=mediapipe&logoColor=white" alt="MediaPipe" /> |
| **LLM · RAG** | <img src="https://img.shields.io/badge/LangChain-9CC3EC?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" /> <img src="https://img.shields.io/badge/LangGraph-F2B5D4?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph" /> <img src="https://img.shields.io/badge/OpenAI%20API-C3AEEF?style=flat-square&logoColor=white" alt="OpenAI API" /> <img src="https://img.shields.io/badge/Gemini-9CC3EC?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini" /> <img src="https://img.shields.io/badge/pgvector-F2B5D4?style=flat-square&logo=postgresql&logoColor=white" alt="pgvector" /> <img src="https://img.shields.io/badge/ChromaDB-C3AEEF?style=flat-square&logoColor=white" alt="ChromaDB" /> <img src="https://img.shields.io/badge/FAISS-9CC3EC?style=flat-square&logoColor=white" alt="FAISS" /> |
| **데이터** | <img src="https://img.shields.io/badge/Pandas-9CC3EC?style=flat-square&logo=pandas&logoColor=white" alt="Pandas" /> <img src="https://img.shields.io/badge/NumPy-F2B5D4?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" /> <img src="https://img.shields.io/badge/Jupyter-C3AEEF?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter" /> |
| **백엔드 · DB** | <img src="https://img.shields.io/badge/FastAPI-9CC3EC?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" /> <img src="https://img.shields.io/badge/Django-F2B5D4?style=flat-square&logo=django&logoColor=white" alt="Django" /> <img src="https://img.shields.io/badge/SQLAlchemy-C3AEEF?style=flat-square&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy" /> <img src="https://img.shields.io/badge/MySQL-9CC3EC?style=flat-square&logo=mysql&logoColor=white" alt="MySQL" /> <img src="https://img.shields.io/badge/PostgreSQL-F2B5D4?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" /> |
| **앱** | <img src="https://img.shields.io/badge/Flutter-C3AEEF?style=flat-square&logo=flutter&logoColor=white" alt="Flutter" /> |
| **DevOps · 도구** | <img src="https://img.shields.io/badge/Docker-9CC3EC?style=flat-square&logo=docker&logoColor=white" alt="Docker" /> <img src="https://img.shields.io/badge/GitHub%20Actions-F2B5D4?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" /> <img src="https://img.shields.io/badge/Oracle%20Cloud-C3AEEF?style=flat-square&logo=oracle&logoColor=white" alt="Oracle Cloud" /> <img src="https://img.shields.io/badge/Render-9CC3EC?style=flat-square&logo=render&logoColor=white" alt="Render" /> <img src="https://img.shields.io/badge/Railway-F2B5D4?style=flat-square&logo=railway&logoColor=white" alt="Railway" /> <img src="https://img.shields.io/badge/Git-C3AEEF?style=flat-square&logo=git&logoColor=white" alt="Git" /> |

---

## 🩵 Links

- **E-mail**: <syeonris72@gmail.com>
- **GitHub**: [@syeonris72](https://github.com/syeonris72)
- **Blog**: [Tistory](https://syeonris72.tistory.com/) & [Velog](https://velog.io/@syeonris72)
