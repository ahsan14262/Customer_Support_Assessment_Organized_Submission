# Short implementation explanation / viva guide

"My project is an AI Powered Customer Support and Issue Management System. I created a sample dataset of 24 fictional customer complaints in CSV format. Each record includes a customer ID, customer name, complaint category, priority, complaint text, and rating.

I used Python and Pandas to load and validate the data. I used string cleaning to normalize complaint text, dictionaries to store category keywords, loops to check keywords, conditions to assign categories and priorities, and functions to avoid repeating code. I also used exception handling for missing or invalid files.

The application displays complaint records, category and priority statistics, and the three main high-priority issue areas. For AI analysis, it creates a structured prompt that I can run in ChatGPT or Claude. I then compare the AI classifications with Python's rule-based classifications and investigate differences by checking the original complaint.

AI can help identify recurring concerns and draft polite replies, but it can make mistakes. Therefore, I do not send AI responses automatically. A human agent must validate them, especially for payments, missing deliveries, and product safety. I also avoid sharing unnecessary personal information.

The current application is an educational prototype. It could later be expanded with secure CRM integration, ticket assignment, role-based access, audit logs, and human approval."
