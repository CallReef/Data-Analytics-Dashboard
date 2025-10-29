from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import FileResponse, StreamingResponse
from typing import Optional
import pandas as pd
import io
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import tempfile
import os

from app.services.data_service import DataService

router = APIRouter()
data_service = DataService()

@router.get("/csv/{symbol}")
async def export_csv(
    symbol: str,
    period: str = Query("1mo", description="Data period"),
    include_indicators: bool = Query(True, description="Include technical indicators")
):
    """Export stock data as CSV"""
    try:
        # Fetch data
        df = await data_service.fetch_stock_data(symbol.upper(), period)
        
        if include_indicators:
            df = data_service.calculate_technical_indicators(df)
        
        # Create CSV in memory
        output = io.StringIO()
        df.to_csv(output, index=False)
        output.seek(0)
        
        # Create response
        response = StreamingResponse(
            io.BytesIO(output.getvalue().encode('utf-8')),
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={symbol}_data_{period}.csv"}
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/pdf/{symbol}")
async def export_pdf(
    symbol: str,
    period: str = Query("1mo", description="Data period"),
    include_indicators: bool = Query(True, description="Include technical indicators")
):
    """Export stock data as PDF report"""
    try:
        # Fetch data
        df = await data_service.fetch_stock_data(symbol.upper(), period)
        
        if include_indicators:
            df = data_service.calculate_technical_indicators(df)
        
        # Get summary data
        summary = data_service.get_market_summary([symbol.upper()])
        trend_analysis = data_service.get_trend_analysis(df)
        
        # Create PDF
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=1  # Center alignment
        )
        story.append(Paragraph(f"Stock Analysis Report - {symbol.upper()}", title_style))
        story.append(Spacer(1, 12))
        
        # Summary section
        story.append(Paragraph("Summary", styles['Heading2']))
        story.append(Spacer(1, 12))
        
        if symbol.upper() in summary:
            data = summary[symbol.upper()]
            summary_data = [
                ['Metric', 'Value'],
                ['Current Price', f"${data.get('current_price', 'N/A')}"],
                ['Change', f"${data.get('change', 'N/A')} ({data.get('change_percent', 'N/A')}%)"],
                ['Volume', f"{data.get('volume', 'N/A'):,}"],
                ['Market Cap', f"${data.get('market_cap', 'N/A'):,}" if data.get('market_cap') != 'N/A' else 'N/A'],
                ['P/E Ratio', data.get('pe_ratio', 'N/A')]
            ]
            
            summary_table = Table(summary_data)
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(summary_table)
        
        story.append(Spacer(1, 20))
        
        # Trend Analysis
        story.append(Paragraph("Trend Analysis", styles['Heading2']))
        story.append(Spacer(1, 12))
        
        trend_data = [
            ['Analysis', 'Value'],
            ['Trend', trend_analysis.get('trend', 'N/A')],
            ['Support Level', f"${trend_analysis.get('support_level', 'N/A')}"],
            ['Resistance Level', f"${trend_analysis.get('resistance_level', 'N/A')}"],
            ['Current Price', f"${trend_analysis.get('current_price', 'N/A')}"],
            ['SMA 20', f"${trend_analysis.get('sma_20', 'N/A')}"],
            ['SMA 50', f"${trend_analysis.get('sma_50', 'N/A')}"]
        ]
        
        trend_table = Table(trend_data)
        trend_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(trend_table)
        
        story.append(Spacer(1, 20))
        
        # Data table (last 10 rows)
        story.append(Paragraph("Recent Data (Last 10 Days)", styles['Heading2']))
        story.append(Spacer(1, 12))
        
        recent_data = df.tail(10)
        data_headers = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume']
        if include_indicators and 'SMA_20' in recent_data.columns:
            data_headers.extend(['SMA 20', 'RSI'])
        
        data_rows = [data_headers]
        for _, row in recent_data.iterrows():
            row_data = [
                row['Date'].strftime('%Y-%m-%d') if pd.notna(row['Date']) else 'N/A',
                f"${row['Open']:.2f}",
                f"${row['High']:.2f}",
                f"${row['Low']:.2f}",
                f"${row['Close']:.2f}",
                f"{int(row['Volume']):,}"
            ]
            if include_indicators and 'SMA_20' in recent_data.columns:
                row_data.extend([
                    f"${row['SMA_20']:.2f}" if pd.notna(row['SMA_20']) else 'N/A',
                    f"{row['RSI']:.2f}" if pd.notna(row['RSI']) else 'N/A'
                ])
            data_rows.append(row_data)
        
        data_table = Table(data_rows)
        data_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(data_table)
        
        # Footer
        story.append(Spacer(1, 30))
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=8,
            alignment=1  # Center alignment
        )
        story.append(Paragraph(f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", footer_style))
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        
        # Return PDF
        response = StreamingResponse(
            io.BytesIO(buffer.getvalue()),
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={symbol}_report_{period}.pdf"}
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))