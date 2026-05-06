# MyAnimeList Wrapped

A data analytics project that builds a personalized “Spotify Wrapped”-style report for anime viewing history using the MyAnimeList API, Python, and MySQL.

## Overview

This project extracts a user's anime list from the MyAnimeList API, stores it in a structured relational database, and performs exploratory data analysis to generate insights about viewing habits such as:

- Completion rate
- Status distribution (watching, completed, dropped, etc.)
- Top-rated anime

## How to Run the Project

Clone the repository
```bash
git clone https://github.com/yourusername/mal-wrapped.git
cd mal-wrapped
```
Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```
Install dependencies 
```bash
pip install -r requirements.txt
```
Set up environment variables in a .env file
```
ACCESS_TOKEN=your_mal_access_token
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=mal_wrapped_db
```
Run pipeline
```bash
python main.py
```
Explore analysis in analysis.ipynb

## Tableau Dashboard
Interactive Dashboard: 
https://public.tableau.com/views/MyAnimeListWrapped/Dashboard1?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link