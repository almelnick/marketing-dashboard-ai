# 🚀 Marketing Dashboard AI

An intelligent marketing analytics dashboard powered by AI. This application aggregates data from multiple marketing platforms and provides automated insights, recommendations, and performance analysis.

## Features

- **Multi-Platform Integrations**: Connect to various marketing platforms
  - E-commerce: Shopify, WooCommerce
  - Social Media Advertising: Meta Ads (Facebook/Instagram)
  - Email Marketing: Klaviyo, Mailchimp, MailerLite
  - Analytics: Google Analytics 4
  - CSV Upload: Import custom data

- **AI-Powered Analysis**: Automated insights and recommendations based on your marketing data
- **Real-time KPIs**: Track revenue, AOV, conversion rates, ROAS, and more
- **Intelligent Onboarding**: Guided setup based on your business type
- **Visual Analytics**: Interactive charts and graphs using Plotly
- **Performance Monitoring**: Channel comparison and anomaly detection

## Project Structure

```
marketing-dashboard-ai/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .streamlit/
│   └── config.toml                # Streamlit configuration
├── integrations/
│   ├── __init__.py
│   ├── manager.py                 # Integration management system
│   └── connectors/
│       ├── __init__.py
│       ├── ga4_connector.py       # Google Analytics 4
│       ├── meta_connector.py      # Meta Ads (Facebook/Instagram)
│       ├── shopify_connector.py   # Shopify
│       ├── woocommerce_connector.py  # WooCommerce
│       ├── klaviyo_connector.py   # Klaviyo
│       ├── mailchimp_connector.py # Mailchimp
│       ├── mailerlite_connector.py # MailerLite
│       └── csv_connector.py       # CSV Upload
├── utils/
│   ├── __init__.py
│   ├── ai_analyzer.py             # AI-powered data analysis
│   ├── data_processor.py          # Data processing and KPI calculation
│   └── intelligent_onboarding.py  # Smart onboarding flow
└── dashboards/
    ├── __init__.py
    └── ecommerce_dashboard.py     # E-commerce specific dashboard
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd marketing-dashboard-ai
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

The dashboard will open in your default browser at `http://localhost:8501`

## Usage

### First-Time Setup (Onboarding)

When you first launch the app, you'll go through an intelligent onboarding process:

1. **Business Profile**: Select your business type (e-commerce, SaaS, agency, etc.)
2. **Goals & Metrics**: Choose your primary marketing goals
3. **Integrations**: Configure connections to your marketing platforms

### Dashboard Navigation

The main dashboard includes several sections:

- **Dashboard Principal**: Overview of all your marketing metrics
- **Configurar Integraciones**: Add or modify platform connections
- **Análisis IA**: AI-powered insights and recommendations
- **Reportes**: Detailed performance reports
- **Configuración**: Application settings

### Connecting Integrations

#### Google Analytics 4
1. Navigate to "Configurar Integraciones" → "Analytics"
2. Enter your GA4 Property ID
3. Paste your Service Account JSON credentials
4. Test the connection

#### Meta Ads
1. Navigate to "Configurar Integraciones" → "Social Media"
2. Enter your Access Token from Meta for Developers
3. Enter your Ad Account ID (with 'act_' prefix)
4. Test the connection

#### E-commerce Platforms
- **Shopify**: Enter shop domain and access token
- **WooCommerce**: Enter store URL, consumer key, and consumer secret

#### Email Marketing
- **Klaviyo**: Enter API key
- **Mailchimp**: Enter API key and server prefix
- **MailerLite**: Enter API key

#### CSV Upload
Upload custom data files and map columns to standard fields.

## Development

### Key Components

**IntegrationManager** (`integrations/manager.py`):
- Manages all platform connections
- Handles data fetching and synchronization
- Stores configuration securely

**AIAnalyzer** (`utils/ai_analyzer.py`):
- Analyzes marketing data using AI algorithms
- Generates insights and recommendations
- Detects anomalies and trends

**DataProcessor** (`utils/data_processor.py`):
- Calculates KPIs (ROI, ROAS, conversion rates, etc.)
- Aggregates data from multiple sources
- Generates performance reports

**IntelligentOnboarding** (`utils/intelligent_onboarding.py`):
- Guides users through initial setup
- Recommends integrations based on business type
- Collects user preferences and goals

### Adding New Integrations

To add a new integration:

1. Create a new connector in `integrations/connectors/`:
```python
class NewPlatformConnector:
    def __init__(self, config):
        self.config = config

    def fetch_data(self, start_date, end_date):
        # Implementation
        pass

    def test_connection(self):
        # Implementation
        pass
```

2. Register it in `integrations/manager.py`
3. Add configuration UI in `app.py`

## Configuration

### Streamlit Configuration

The `.streamlit/config.toml` file contains app settings:
- Theme colors
- Server configuration
- Browser settings

### Environment Variables

For production deployments, consider using environment variables for sensitive data:
- API keys
- Access tokens
- Database credentials

## Troubleshooting

### Common Issues

**Import Errors**:
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify Python version is 3.8+

**Connection Failures**:
- Check API credentials are correct
- Verify network connectivity
- Ensure API rate limits aren't exceeded

**Data Not Loading**:
- Confirm date range is valid
- Check integration status in sidebar
- Review error messages in the app

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
- Create an issue in the GitHub repository
- Contact the development team

## Roadmap

Upcoming features:
- [ ] Google Ads integration
- [ ] TikTok Ads integration
- [ ] Advanced forecasting models
- [ ] Automated report scheduling
- [ ] Team collaboration features
- [ ] Custom dashboard builder
- [ ] Mobile app support

---

Built with ❤️ using Streamlit, Pandas, and AI
