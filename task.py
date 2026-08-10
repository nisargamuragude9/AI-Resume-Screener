def create_prompt(resume, jd):

    return f"""
You are an ATS Resume Screener.

Analyze the resume against the job description.

Return the response in this exact format:

## Resume Screening Report

**Match Percentage:** __%

**Matching Skills**
- Skill 1
- Skill 2

**Missing Skills**
- Skill 1
- Skill 2

**Strengths**
- Point 1
- Point 2

**Weaknesses**
- Point 1
- Point 2

**Verdict**
✅ Strong
⚠️ Moderate
❌ Weak

Resume:
{resume}

Job Description:
{jd}
"""