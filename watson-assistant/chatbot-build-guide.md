# Watson Assistant Chatbot Build Guide

Use this file while creating your IBM Watson Assistant chatbot. The Flask app already knows how to embed Watson Web Chat after you add the three web chat values to `.env`.

## Assistant Name

CareerBot - Resume and Career Guidance Assistant

## Main Actions

Create these actions in Watson Assistant.

### 1. Greeting

Example user phrases:

- hi
- hello
- hey
- start
- what can you do

Assistant response:

```text
Hi, I am CareerBot. I can help you improve your resume, choose skills to learn, prepare for interviews, and explore beginner-friendly career paths.
```

### 2. Resume Improvement Tips

Example user phrases:

- how can I improve my resume
- give me resume tips
- what should I add to my resume
- how do I make my resume better
- resume feedback

Assistant response:

```text
Start with these improvements:
1. Add a clear skills section.
2. Add 2-3 projects with tools used and outcomes.
3. Use action words such as built, designed, analyzed, and deployed.
4. Add measurable results where possible.
5. Keep formatting clean and easy to scan.
```

### 3. Career Path Suggestion

Example user phrases:

- which career should I choose
- suggest a career path
- what job suits my skills
- I know python what should I do
- I like coding what career is good

Assistant response:

```text
If you enjoy coding, start with Web Developer or Software Developer. If you enjoy working with data, explore Data Analyst. If you like deployment, servers, and tools, explore Cloud or DevOps. Choose one path, build 2 strong projects, and add them to your resume.
```

### 4. Skills To Learn

Example user phrases:

- what skills should I learn
- suggest technical skills
- skills for placement
- skills for software developer
- skills for data analyst

Assistant response:

```text
For a beginner, learn these in order:
1. Git and GitHub
2. HTML, CSS, and JavaScript
3. Python
4. SQL
5. One framework such as Flask or React
6. Basic Docker

Then build projects that prove these skills.
```

### 5. Interview Preparation

Example user phrases:

- help me prepare for interview
- interview tips
- common interview questions
- how to answer HR questions
- technical interview preparation

Assistant response:

```text
Prepare in three parts:
1. Resume questions: explain every project on your resume.
2. Technical basics: programming, SQL, web concepts, and problem solving.
3. HR questions: introduce yourself, strengths, weakness, why this role, and future goals.

Practice answers aloud so you sound natural.
```

### 6. Project Explanation

Example user phrases:

- explain this project
- how should I explain careerbot
- viva explanation
- project summary
- what is this project about

Assistant response:

```text
CareerBot is a web application that analyzes resumes and provides career guidance. The Flask backend extracts resume text and applies structured logic to find skills, missing sections, resume score, and career recommendations. IBM Watson Assistant provides conversational career support, IBM App ID handles authentication, and Docker makes the app portable for deployment.
```

### 7. Goodbye

Example user phrases:

- bye
- goodbye
- thanks
- thank you
- see you

Assistant response:

```text
You are welcome. Keep improving your resume one project at a time.
```

## Optional Entities

You can add these entities later, after the basic chatbot works.

### @career_path

Values:

- software developer
- web developer
- data analyst
- cloud engineer
- devops engineer

### @skill

Values:

- python
- java
- javascript
- html
- css
- sql
- flask
- react
- docker
- git

## Web Chat Integration

After your assistant actions are ready:

1. Open your Watson Assistant.
2. Go to `Integrations`.
3. Open `Web chat`.
4. Copy the generated values.
5. Put them in `.env`:

```env
WATSON_INTEGRATION_ID=your-integration-id
WATSON_REGION=your-region
WATSON_SERVICE_INSTANCE_ID=your-service-instance-id
```

Restart the Flask server and reload `http://localhost:5001`.

## Viva Explanation

Say this:

```text
The chatbot is built using IBM Watson Assistant. I created actions for resume tips, career path suggestions, interview preparation, skill recommendations, and project explanation. The web chat integration is embedded in my Flask web application using the official Watson Assistant web chat script.
```
