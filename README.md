# 📊 Data Analytics Dashboard

[![CI](https://github.com/CallReef/Data-Analytics-Dashboard/actions/workflows/ci.yml/badge.svg)](https://github.com/CallReef/Data-Analytics-Dashboard/actions/workflows/ci.yml)

A comprehensive full-stack data analytics dashboard built with **FastAPI** and **Next.js 16**, featuring real-time financial data visualization, technical analysis, and professional export capabilities.

![Dashboard Preview](https://img.shields.io/badge/Next.js-16-black?style=for-the-badge&logo=next.js)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green?style=for-the-badge&logo=fastapi)
![TypeScript](https://img.shields.io/badge/TypeScript-5.3.2-blue?style=for-the-badge&logo=typescript)
![React](https://img.shields.io/badge/React-19.2.0-blue?style=for-the-badge&logo=react)

## 🚀 Features

### 📈 Real-time Data Analysis
- **Live Financial Data**: Real-time stock and cryptocurrency data from Yahoo Finance
- **Interactive Charts**: Beautiful, responsive visualizations using Recharts
- **Technical Indicators**: Professional-grade analysis with RSI, MACD, Moving Averages, Bollinger Bands
- **Trend Analysis**: Support/resistance levels and market sentiment

### 💼 Professional Tools
- **Export Capabilities**: CSV and PDF export with professional reports
- **User Authentication**: Secure JWT-based authentication system
- **Dashboard Management**: Save and manage custom dashboards
- **Responsive Design**: Modern UI optimized for desktop and mobile

### ⚡ Performance & UX
- **Auto-refresh**: Real-time data updates every 30 seconds
- **Caching**: Intelligent data caching with React Query
- **Loading States**: Smooth loading indicators and error handling
- **Type Safety**: End-to-end TypeScript for better development experience

## 🛠 Tech Stack

### Backend (FastAPI)
- **FastAPI 0.104.1** - High-performance async web framework
- **Python 3.11+** - Modern Python with async/await support
- **Pandas & NumPy** - Efficient data processing and analysis
- **SQLAlchemy 2.0** - Modern database ORM
- **yfinance** - Yahoo Finance API integration
- **ReportLab** - Professional PDF generation
- **JWT Authentication** - Secure user management

### Frontend (Next.js 16)
- **Next.js 16** - Latest React framework with App Router
- **React 19** - Latest React with enhanced performance
- **TypeScript 5.3.2** - Full type safety
- **Tailwind CSS** - Utility-first CSS framework
- **Recharts** - Interactive chart library
- **React Query** - Server state management and caching
- **Bun** - Fast package manager and runtime

### Database & Deployment
- **SQLite** - Development database
- **PostgreSQL** - Production database support
- **Docker** - Containerized deployment
- **Docker Compose** - Multi-service orchestration

## 📦 Quick Start

### Prerequisites
- **Python 3.11+**
- **Node.js 18+** or **Bun**
- **Docker** (optional)

### 🐳 Docker Setup (Recommended)
```bash
# Clone the repository
git clone https://github.com/CallReef/Data-Analytics-Dashboard.git
cd Data-Analytics-Dashboard

# Start the entire stack
docker-compose up --build
```

This will start:
- Backend API at `http://localhost:8000`
- Frontend at `http://localhost:3000`
- API Documentation at `http://localhost:8000/docs`

### 🔧 Manual Setup

#### Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup
```bash
cd frontend

# Install dependencies with Bun (faster)
bun install

# Or with npm
npm install

# Start development server
bun run dev
# Or: npm run dev
```

## 📊 API Documentation

### 🔗 Data Endpoints
```http
GET /api/data/{symbol}              # Get stock data with technical indicators
GET /api/data/{symbol}/summary      # Get summary statistics
GET /api/data/market/summary        # Get market overview
GET /api/data/{symbol}/trend        # Get trend analysis
```

### 📤 Export Endpoints
```http
GET /api/export/csv/{symbol}        # Export data as CSV
GET /api/export/pdf/{symbol}        # Export professional PDF report
```

### 🔐 Authentication Endpoints
```http
POST /api/auth/register             # User registration
POST /api/auth/token                # User login
GET /api/auth/me                    # Get current user info
```

### 📋 System Endpoints
```http
GET /                              # API information
GET /health                        # Health check
GET /docs                          # Interactive API documentation
```

## 🎯 Usage Guide

### 1. **Select Asset**
Choose from supported stocks (AAPL, GOOGL, MSFT, etc.) or cryptocurrencies (BTC-USD, ETH-USD, etc.)

### 2. **Choose Time Period**
Select from 1 day to maximum available historical data

### 3. **Analyze Data**
- View interactive price charts
- Analyze technical indicators (RSI, MACD, Moving Averages)
- Identify trends and support/resistance levels

### 4. **Export Reports**
- Download CSV files for further analysis
- Generate professional PDF reports
- Share insights with stakeholders

## 📈 Supported Assets

### 📊 Stocks
**Technology**: AAPL, GOOGL, MSFT, AMZN, TSLA, META, NVDA, NFLX  
**Finance**: JPM, BAC, WFC, GS  
**Healthcare**: JNJ, PFE, UNH  

### 🪙 Cryptocurrencies
**Major**: BTC-USD, ETH-USD, ADA-USD, DOT-USD, LINK-USD  
**Altcoins**: SOL-USD, MATIC-USD, AVAX-USD  

## ⚙️ Configuration

### Backend Environment (.env)
```env
DATABASE_URL=sqlite:///./data_dashboard.db
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### Frontend Environment (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=Data Analytics Dashboard
```

## 🚀 Deployment

### 🌐 Production Deployment

#### Backend (Railway/Render/Heroku)
1. Connect your GitHub repository
2. Set environment variables
3. Deploy automatically

#### Frontend (Vercel/Netlify)
1. Connect your GitHub repository
2. Set build command: `bun run build`
3. Set output directory: `.next`
4. Deploy automatically

### 🐳 Docker Production
```bash
# Build production images
docker-compose -f docker-compose.prod.yml up --build

# Scale services
docker-compose up --scale backend=3 --scale frontend=2
```

## 🧪 Development

### 🔧 Development Commands
```bash
# Backend development
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Frontend development
cd frontend
bun run dev

# Run tests
cd backend && pytest
cd frontend && bun test

# Build for production
cd frontend && bun run build
```

### 🏗️ Project Structure
```
Data-Analytics-Dashboard/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API endpoints (data, auth, export)
│   │   ├── core/          # Configuration & database
│   │   ├── models/        # Database models
│   │   └── services/      # Business logic
│   ├── main.py            # FastAPI application
│   ├── tests/             # Pytest suite
│   └── requirements.txt    # Python dependencies
├── frontend/               # Next.js 16 frontend
│   ├── app/               # App Router pages
│   ├── components/        # React components
│   └── package.json       # Node.js dependencies
├── docker-compose.yml     # Docker orchestration
├── start.sh                # Convenience start script
└── README.md              # This file
```

## 🧪 Testing

```bash
# Backend tests
cd backend && python -m pytest tests/ -v

# Frontend production build
cd frontend && npm run build
```

## 🔄 Continuous Integration

Every push runs the backend test suite and a production build of the frontend in
GitHub Actions - see the badge at the top of this file. The workflow lives in
[`.github/workflows/ci.yml`](.github/workflows/ci.yml).

## 🔒 Security Features

- **JWT Authentication** with secure token management
- **Password Hashing** using bcrypt with salt
- **CORS Protection** with configurable origins
- **Input Validation** with Pydantic models
- **Rate Limiting** to prevent abuse
- **Environment Variables** for sensitive configuration

## 📊 Performance Metrics

- **API Response Time**: < 500ms for data requests
- **Chart Rendering**: < 100ms for updates
- **Export Generation**: < 2s for PDF reports
- **Bundle Size**: Optimized with code splitting
- **Mobile Performance**: 90+ Lighthouse score

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### 📝 Development Guidelines
- Follow TypeScript best practices
- Write tests for new features
- Update documentation as needed
- Follow the existing code style

## 📸 Live demo

Screenshots captured from a local run of this project:

[![Data-Analytics-Dashboard demo](https://callreef-demos.space.mcode.io/assets/analytics.png)](https://callreef-demos.space.mcode.io)

**[View the full demo gallery →](https://callreef-demos.space.mcode.io)** — the other projects in this portfolio are captured there too.

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Yahoo Finance** for providing reliable market data
- **Recharts** for beautiful chart components
- **FastAPI** and **Next.js** communities for excellent documentation
- **Bun** team for the fast JavaScript runtime

## 📞 Support & Community

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/your-repo/issues)
- 💡 **Feature Requests**: [GitHub Discussions](https://github.com/your-repo/discussions)
- 📖 **Documentation**: [Wiki](https://github.com/your-repo/wiki)
- 💬 **Discord**: [Join our community](https://discord.gg/your-invite)

---

<div align="center">

**Built with ❤️ for data enthusiasts and financial analysts**

[![GitHub stars](https://img.shields.io/github/stars/your-repo?style=social)](https://github.com/your-repo)
[![GitHub forks](https://img.shields.io/github/forks/your-repo?style=social)](https://github.com/your-repo)
[![GitHub issues](https://img.shields.io/github/issues/your-repo)](https://github.com/your-repo/issues)

</div>
