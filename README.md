# 📡 Wireshark Network Traffic Dashboard

A powerful and interactive network traffic analysis dashboard built with Streamlit. This application allows you to upload Wireshark CSV files and visualize network traffic patterns, protocols, top source/destination IPs, and more.

## Features

- 📊 **Dashboard Metrics**: Display total packets, total data transferred, unique source IPs, and unique destination IPs
- 📌 **Protocol Analysis**: Visualize protocol distribution with interactive pie charts
- 🌍 **Network Analysis**: Analyze top source and destination IPs
- 📈 **Data Visualization**: Interactive charts powered by Plotly
- 📄 **Raw Data Preview**: View the first 20 rows of uploaded CSV data
- 🎯 **User-Friendly Interface**: Simple file upload and intuitive layout

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd wireshark_dashboard
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Streamlit application:
```bash
streamlit run app.py
```

2. Open your browser and navigate to `http://localhost:8501`

3. Upload a Wireshark CSV file using the file uploader

4. Explore the dashboard:
   - View raw data preview
   - Check summary metrics
   - Analyze protocol distribution
   - Review top source and destination IPs

## CSV Format

The Wireshark CSV file should contain the following columns:
- `Time`: Packet timestamp
- `Source`: Source IP address
- `Destination`: Destination IP address
- `Protocol`: Network protocol (TCP, UDP, DNS, etc.)
- `Length`: Packet length in bytes

## Project Structure

```
wireshark_dashboard/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── Wireshard_pro_data.csv      # Sample data file
├── .gitignore                  # Git ignore file
└── README.md                   # This file
```

## Technologies Used

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive visualization
- **Python**: Programming language

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues or questions, please open an issue in the repository.
