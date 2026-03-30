# OUTLINE AUDITOR

## Introduction

When faculty edits the course outline, an activity is pushed to a different week, there is a domino effect in the entire outline, requiring the faculty to manually edit each of the activities and place them correctly across the timeline keeping workload balanced and maintaining course contraints
**Outline Auditor** is a tool that would save them hours, 
User uploads an outline, a dashboard is displayed seeking users approval if they want to edit any of the fields in the parsed outline or add any constraints that were not explicitly mentioned in the outline. user asks the tool to push an activity to a different week, tool analysis if the activity could be pushed to a different week while keeping it within contraints. It cascades rest of the activities too while keeping workload balanced throughout the weeks. 
For now the application just balances the workload for the outline that has been uploadedd, in further stages of this project it will be balancing the activities while keeping the course load from other courses of the same program in mind. 

---

##  Running the application 

- Clone the repo
- Install [Docker](https://www.docker.com/)  
- cd to the project
- Run  `docker-compose up --build`
- Access application on browser `http://localhost:8080`.

---

## Tech-Stack 
 
- Backend : Flask
- Frontend : React
- LLM : Qwen/Qwen2.5-7B
- text extraction libraries : pdfplumber, Document, BeautifulSoup
- Database : SQLalchemy, PostgreSQL
