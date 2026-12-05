# 07. Reflection

## 1. From First Prompt to Launch

I started working on my personal portfolio locally using Visual Studio Code. Before creating the website, I prepared the project structure, requirements, design documentation and initial files. I also created a public GitHub repository to keep track of my progress and changes.

After preparing the initial project, I wrote a detailed prompt for Bolt.new. I described the website structure, visual design, three languages (Kazakh, Russian and English), navigation, project cards and contact form.

However, the development process was not completely smooth. After connecting my GitHub repository to Bolt.new, the platform took a long time to process the project. Eventually, it generated the website, but it did not properly verify whether the generated website actually opened and worked. When I tried to launch it, the website did not open correctly.

I then used Claude to help investigate the problem and continued making corrections locally in VS Code. This allowed me to inspect the actual files, identify problems and make changes instead of blindly trusting the generated result. After completing the necessary corrections, I uploaded the website files to InfinityFree and published the website.

## 2. What I Verified

During testing, I checked the website's navigation, language switching, responsiveness and contact form. I also tested keyboard navigation using the Tab key to make sure that interactive elements could be accessed without a mouse.

I personally checked the Kazakh translation on the website and discovered an important content error. On the home and Education pages, the university name was incorrectly displayed as "ҚазҰТУ" (a different university) instead of "ҚБТУ". I corrected this translation because the university name is important personal information and must be accurate.

Another testing contribution came from my classmate Elvira. She checked the website on her phone and did not identify any major problems with its display or navigation. The website opened correctly on her phone.

This experience taught me that AI-generated code should never be accepted without verification. AI tools can save development time, but they do not always understand the project context or detect incorrect content. Human testing is still necessary, especially for personal information, translations and actual browser behaviour.

## 3. Remaining Limitations

Although the website is functional, some limitations remain.

First, the website depends on JavaScript for language switching and rendering translated content. If JavaScript is disabled, the free hosting shows only its own message instead of the site.

Second, the website is currently maintained through manual file uploads to InfinityFree. This means that every update requires uploading the modified files again. An automated deployment workflow would make maintenance easier.

Finally, the current portfolio is designed for one person. It does not support multiple student profiles, user accounts or personal content management. These features were intentionally excluded from the original static website scope.

## 4. Next Improvement

If I continued developing this project, I would consider transforming it into a platform for multiple students rather than keeping it as a single personal portfolio.

Each student could register, authenticate and create their own profile. They could upload a profile photograph, add information about their education, interests and achievements, and manage their projects.

I would also improve the project cards by making them clickable. When a visitor clicks a project icon or card, they should be redirected to the corresponding GitHub repository or project page.

Another improvement would be implementing automatic deployment through GitHub Actions, so that website updates could be published without manually uploading files.

Overall, this assignment helped me understand that building a website is not only about generating code. Planning, reviewing, testing, correcting mistakes and deploying the final product are equally important parts of software development.
