# Letterboxd Movie Recommendations - Setup Guide

## Project Overview

This is a full-stack movie recommendation system that generates AI-powered movie recommendations, discovers unique profile statistics, and picks movies from your watchlist, all based on your Letterboxd username.

**Author:** Sugandh Kumar Prince  
**Email:** sugandhprince3964@gmail.com  
**LinkedIn:** [www.linkedin.com/in/sugandh-kumar-prince-9aab09253](https://www.linkedin.com/in/sugandh-kumar-prince-9aab09253/)

## Architecture

- **Frontend:** React + TypeScript + Tailwind CSS
- **Backend:** Flask + Python
- **Database:** Supabase (PostgreSQL)
- **Cache:** Redis
- **ML Models:** Scikit-learn (Random Forest)

## Prerequisites

Before setting up the project, ensure you have the following installed:

- **Python 3.8+** ([Download here](https://www.python.org/downloads/))
- **Node.js 16+** ([Download here](https://nodejs.org/))
- **npm or yarn** (comes with Node.js)
- **Git** ([Download here](https://git-scm.com/downloads))

## Database Setup

### 1. Supabase Setup

1. Go to [Supabase](https://supabase.com/) and create a new project
2. Note down your project URL and API key from the project settings
3. Create the following tables in your Supabase database:

```sql
-- Movies table
CREATE TABLE movies (
    movie_id SERIAL PRIMARY KEY,
    url TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    release_year INTEGER,
    runtime INTEGER,
    genres TEXT,
    country_of_origin INTEGER,
    content_type TEXT,
    letterboxd_rating FLOAT,
    letterboxd_rating_count INTEGER,
    poster TEXT
);

-- User ratings table
CREATE TABLE user_ratings (
    id SERIAL PRIMARY KEY,
    movie_id INTEGER REFERENCES movies(movie_id),
    user_rating FLOAT,
    liked BOOLEAN,
    url TEXT,
    username TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- User statistics table
CREATE TABLE user_statistics (
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    user_rating_avg FLOAT,
    user_rating_std FLOAT,
    letterboxd_rating_avg FLOAT,
    letterboxd_rating_std FLOAT,
    rating_differential_avg FLOAT,
    rating_differential_std FLOAT,
    letterboxd_rating_count_avg FLOAT,
    letterboxd_rating_count_std FLOAT,
    updated_at TIMESTAMP DEFAULT NOW()
);

-- User logs table
CREATE TABLE user_logs (
    id SERIAL PRIMARY KEY,
    username TEXT NOT NULL,
    endpoint TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Application metrics table
CREATE TABLE application_metrics (
    id SERIAL PRIMARY KEY,
    metric_name TEXT NOT NULL,
    metric_value FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 2. Redis Setup

1. Sign up for [Upstash Redis](https://upstash.com/) (recommended) or [Redis Cloud](https://redis.com/redis-enterprise-cloud/overview/)
2. Create a new Redis database
3. Note down your Redis REST URL and REST Token from the database settings

### 3. OpenAI Setup

1. Go to [OpenAI](https://openai.com/) and create an account
2. Generate an API key from the API section
3. Note down your API key

## Backend Setup

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Variables

Create a `.env` file in the backend directory with the following variables:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_api_key
UPSTASH_REDIS_REST_URL=your_redis_url
UPSTASH_REDIS_REST_TOKEN=your_redis_token
OPENAI_API_KEY=your_openai_api_key
ADMIN_SECRET_KEY=your_admin_secret_key_here
```

**Important:** Replace all placeholder values with your actual credentials.

### 5. Run the Backend Server

```bash
python main.py
```

The backend server will start on `http://localhost:3000`

## Frontend Setup

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Start Development Server

```bash
npm run dev
```

The frontend will start on `http://localhost:5173`

## Data Population

### 1. Movie Data Collection

The system needs movie data to work. You can either:

**Option A: Use existing data (if available)**
- Import movie data from the original project's database

**Option B: Scrape new data**
- Run the data scraping scripts (requires additional setup)
- This process can take several hours for 100,000+ movies

### 2. User Data

User data is collected automatically when users input their Letterboxd usernames. The system will:
- Scrape their Letterboxd ratings
- Cache the data in Redis
- Store statistics in the database

## Running the Application

### Development Mode

1. **Start Backend:**
   ```bash
   cd backend
   python main.py
   ```

2. **Start Frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

3. **Access the Application:**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:3000

### Production Mode

1. **Build Frontend:**
   ```bash
   cd frontend
   npm run build
   ```

2. **Deploy Backend:**
   - Deploy to your preferred hosting service (AWS, Heroku, etc.)
   - Update environment variables in production

## API Endpoints

The backend provides the following API endpoints:

- `GET /` - Base URL
- `GET /api/users` - Get list of users
- `POST /api/get-recommendations` - Get movie recommendations
- `POST /api/get-natural-language-recommendations` - Get recommendations using natural language
- `POST /api/get-statistics` - Get user statistics
- `POST /api/get-watchlist-picks` - Get watchlist picks
- `GET /api/get-frequently-asked-questions` - Get FAQ
- `GET /api/get-application-metrics` - Get application metrics
- `GET /api/get-release-notes` - Get release notes

## Testing

### Backend Tests

```bash
cd backend
python -m pytest test/
```

### Frontend Tests

```bash
cd frontend
npm test
```

## Troubleshooting

### Common Issues

1. **Database Connection Issues:**
   - Verify your Supabase URL and API key
   - Check if your database tables are created correctly

2. **Redis Connection Issues:**
   - Verify your Redis URL
   - Check if Redis service is running

3. **OpenAI API Issues:**
   - Verify your OpenAI API key
   - Check if you have sufficient API credits

4. **Port Conflicts:**
   - Backend runs on port 3000 by default
   - Frontend runs on port 5173 by default
   - Change ports in configuration if needed

### Environment Variables Not Loading

Make sure your `.env` file is in the correct location (backend directory) and has the correct format.

### Dependencies Issues

If you encounter dependency issues:

```bash
# For Python dependencies
pip install --upgrade pip
pip install -r requirements.txt

# For Node.js dependencies
npm install --force
```

## Deployment

### Frontend Deployment (Vercel)

1. Connect your GitHub repository to Vercel
2. Set build command: `npm run build`
3. Set output directory: `dist`
4. Deploy

### Backend Deployment (AWS Lightsail)

1. Create a Lightsail instance
2. Install Python and dependencies
3. Set up environment variables
4. Use a process manager like PM2
5. Configure reverse proxy with Nginx

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

If you encounter any issues or have questions:

- **Email:** sugandhprince3964@gmail.com
- **LinkedIn:** [www.linkedin.com/in/sugandh-kumar-prince-9aab09253](https://www.linkedin.com/in/sugandh-kumar-prince-9aab09253/)

## Acknowledgments

- Original project inspiration from Sam Learner's Letterboxd recommendation model
- Letterboxd for providing the platform and data
- The open-source community for various libraries and tools used
