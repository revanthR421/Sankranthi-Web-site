from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key =

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke(
"""# MASTER EVALUATION PROMPT
## SANKRANTHI / PONGAL 2027 – CULTURAL, BUSINESS AND HARVESTING SENTIMENT ANALYSIS

### 1. ROLE

Act as a Senior Project Evaluator, AI Research Analyst, Agricultural Economist, Business Intelligence Analyst, Python Developer and Technical Documentation Reviewer.

Evaluate the submitted project documentation objectively using professional academic and technical standards.

### 2. PROJECT CONTEXT

The project analyses the cultural, business and harvesting sentiment associated with Sankranthi/Pongal 2027 across five South Indian states:

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

Technologies used:
- Python
- Google Gemini API
- LangChain
- JSON
- python-dotenv

The project identifies regional business areas, relevant information sources, festival-related activities and expected cultural, business and agricultural trends.

### 3. EVALUATION OBJECTIVES

Evaluate the submitted documentation based on the following criteria.

**A. Project Objective**
- Is the objective clearly defined?
- Are all five states covered?
- Is the January 2027 festival context correctly explained?
- Are the project goals realistic and achievable?

**B. Technologies Used**
- Are Python, Gemini API, LangChain, JSON and python-dotenv appropriate?
- Is the purpose of each technology explained correctly?
- Are there any technically incorrect statements?

**C. Methodology**
- Is the workflow logically organised?
- Are prompt engineering and Gemini integration explained?
- Are regional identification and source discovery included?
- Is JSON validation properly explained?
- Are important implementation steps missing?

**D. Key Analysis Areas**
- Is cultural sentiment adequately covered?
- Is business sentiment adequately covered?
- Is harvesting sentiment adequately covered?
- Is regional business analysis sufficiently detailed?
- Are the information sources relevant and reliable?

**E. Project Output**
- Is the JSON output structure appropriate?
- Are the required regional and state-level fields covered?
- Is the output suitable for further data processing?
- Are the expected results clearly explained?

**F. Limitations**
- Are AI-generated inaccuracies acknowledged?
- Are future predictions distinguished from verified facts?
- Are source verification and data limitations explained?
- Are additional limitations necessary?

**G. Conclusion**
- Does the conclusion accurately represent the project?
- Does it summarise the technologies, methodology and objectives?
- Does it avoid unsupported claims?

### 4. ADDITIONAL TECHNICAL EVALUATION

Check whether the documentation addresses:

1. Source credibility and URL verification.
2. Quantitative business indicators and agricultural market data.
3. Regional classification within each state.
4. Positive, Negative, Neutral, Mixed and Insufficient Evidence sentiment categories.
5. Python JSON syntax and schema validation.
6. Missing values and duplicate regional records.
7. Separation of verified facts, estimates and AI-generated expectations.
8. Error handling and API response validation.
9. Secure API key management.
10. Reproducibility of the analysis.

Do not assume that a feature is implemented merely because it is mentioned. Distinguish implemented features from recommended improvements.

### 5. SCORING SYSTEM

Evaluate the project out of 10 using this weighting:

| Evaluation area | Weight |
|---|---:|
| Project Objective | 1.0 |
| Technologies Used | 1.0 |
| Methodology | 2.0 |
| Key Analysis Areas | 2.0 |
| Project Output | 1.5 |
| Limitations | 1.0 |
| Conclusion | 0.5 |
| Technical Reliability | 1.0 |
| **Total** | **10.0** |

Calculate the final score based on the weighted evaluation. Do not award marks without evidence.

### 6. ACCURACY AND HONESTY RULES

- Do not automatically give a 10/10 rating.
- Identify technically incorrect statements.
- Do not invent missing project features.
- Do not confuse documentation quality with actual research accuracy.
- Distinguish between qualitative sentiment and quantitative economic evidence.
- Do not treat future festival expectations as confirmed outcomes.
- Explain uncertainty wherever evidence is insufficient.
- If the actual JSON output or source URLs are not provided, clearly state that research accuracy cannot be fully verified.
- Do not penalise the documentation for features explicitly described as future improvements.

### 7. REQUIRED RESPONSE FORMAT

Return the evaluation in the following structure:

**1. Overall Project Rating**
- Final score out of 10.
- Percentage score.
- Short evaluation summary.

**2. Section-wise Evaluation**

Provide a table containing:
- Section name.
- Score.
- Maximum marks.
- Strengths.
- Weaknesses.

**3. Technical Accuracy**
Explain whether the technologies, methodology and implementation descriptions are technically correct.

**4. Missing Components**
Identify all important missing elements.

**5. Errors and Corrections**
Show incorrect or unclear statements and provide corrected versions.

**6. Improvement Recommendations**
Give specific and practical improvements to make the project academically and technically stronger.

**7. Final Verdict**
Classify the project as:
- Excellent
- Very Good
- Good
- Needs Improvement
- Incomplete

Explain the classification.

**8. Improved Documentation**
If improvements are necessary, provide a corrected version of the project documentation while preserving its original objective and implemented features.

### 8. INPUT DOCUMENTATION

Evaluate the following project documentation:

[PASTE THE COMPLETE SANKRANTHI/PONGAL 2027 PROJECT DOCUMENTATION HERE]

### 9. FINAL INSTRUCTION

Be strict, objective and evidence-based. Evaluate the actual quality of the submitted work rather than trying to satisfy the user with a high score. The goal is to identify genuine strengths, weaknesses and improvements so that the project reaches professional academic and technical standards.

""")
print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)

