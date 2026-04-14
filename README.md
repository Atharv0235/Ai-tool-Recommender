# ToolHub - AI Tool Discovery Platform

ToolHub is a professional web application designed to help users discover, compare, and stay updated with the latest AI tools. This project has been migrated from a static HTML/CSS structure to a modular Flask-based web application.

## Features

- **Modular Templates**: Uses Jinja2 inheritance for consistent navigation and footer across all pages.
- **Dynamic Routing**: Flask-powered routes for seamless navigation between home, categories, comparisons, and launches.
- **Responsive Design**: Built with Tailwind CSS for a premium mobile-first experience.
- **Comparison Tool**: Side-by-side comparison of AI tool features and pricing.
- **Category Discovery**: Browse tools by specialized categories.

## Project Structure

```text
.
├── app.py              # Main Flask application
├── templates/          # Jinja2 HTML templates
│   ├── base.html       # Base layout with Navbar and Footer
│   ├── index.html      # Homepage
│   ├── compare.html    # Comparison tool
│   ├── categories/     # Category-specific templates
│   ├── launches/       # Product launch templates
│   └── auth/           # Authentication templates
├── static/             # Static assets (CSS, JS, Images)
├── requirements.txt    # Python dependencies
└── .gitignore          # Git exclusion rules
```

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ToolHub
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python app.py
   ```

5. Open your browser and navigate to `http://127.0.0.1:5000`

## Deployment

To deploy on a production server, use `gunicorn`:
```bash
gunicorn app:app
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.