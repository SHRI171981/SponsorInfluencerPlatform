# Sponsor-Influencer Platform

## Problem statement

Brands that want to advertise through social media creators, and creators who want paid work, struggle to find each other. Deals are arranged through scattered messages, prices are negotiated informally, and nobody oversees the marketplace for fake or abusive accounts.

## Solution

A full-stack web marketplace that connects sponsors and influencers, with admin moderation on top. Sponsors create campaigns and post ad requests with a payment amount. Influencers browse public campaigns, accept requests or negotiate the price, and track their earnings. Admins oversee everyone and flag problem accounts and campaigns. It was built as an IIT Madras capstone project and scored 100/100.

## Tech stack

Python, Flask, SQLAlchemy, SQLite, Jinja2 templates, Werkzeug (password hashing), HTML and CSS.

## Features

- **Three roles**: admin, sponsor and influencer, each with registration or login, a profile and a tailored dashboard
- **Campaigns** with budget, goal, dates and public or private visibility, created and edited by sponsors
- **Ad requests** attached to campaigns, with requirements, payment and a status
- **Price negotiation** between sponsor and influencer, recording each offer, who sent it and when
- **Discovery**: sponsors browse influencers and send outreach; influencers see top campaigns and top sponsors
- **Earnings** view for influencers
- **Admin moderation**: view all sponsors, influencers and campaigns, and flag them
- **Statistics charts** for the admin

## Future steps

- Payments through a payment gateway
- Search and filtering by niche, followers and budget
- In-app messaging and notifications
- Reviews and ratings after a campaign
- A REST API and a separate front end

## Getting started

```bash
pip install -r Requirements.txt
flask run
```

Open http://127.0.0.1:5000/home. The full design and write-up are in `ProjectReport.pdf`.
