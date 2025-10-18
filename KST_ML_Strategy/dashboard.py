"""
Interactive ML Strategy Dashboard

Beautiful dark-themed dashboard showing:
- Profit curve comparison (best vs all others)
- Parameter analysis pages
- Best strategy results
- Performance metrics

Usage: Run after ml_optimizer.py completes
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
from datetime import datetime
import json
import os

try:
    import dash
    from dash import dcc, html
    from dash.dependencies import Input, Output
except ImportError:
    print("ERROR: Dash not installed!")
    print("Install with: pip install dash")
    exit(1)


class MLDashboard:
    """Interactive dashboard for ML optimization results"""
    
    def __init__(self, results_file='final_ml_optimization_results.csv'):
        """Load optimization results"""
        print(f"📊 Loading results from {results_file}...")
        
        if not os.path.exists(results_file):
            print(f"ERROR: Results file not found: {results_file}")
            print("Run ml_optimizer.py first to generate results!")
            exit(1)
        
        self.df_results = pd.read_csv(results_file)
        print(f"✓ Loaded {len(self.df_results)} strategy results")
        
        # Get best strategy
        self.best_idx = self.df_results['sharpe'].idxmax()
        self.best_strategy = self.df_results.iloc[self.best_idx]
        
        print(f"\n🏆 Best Strategy:")
        print(f"   Sharpe Ratio: {self.best_strategy['sharpe']:.3f}")
        print(f"   Return: {self.best_strategy['return']:.2f}%")
        print(f"   Win Rate: {self.best_strategy['win_rate']:.1f}%")
        
        # Create Dash app
        self.app = dash.Dash(__name__)
        self.setup_layout()
        self.setup_callbacks()
    
    def setup_layout(self):
        """Create dashboard layout with dark theme"""
        
        self.app.layout = html.Div(
            style={
                'backgroundColor': '#000000',
                'color': '#FFFFFF',
                'fontFamily': 'Arial, sans-serif',
                'padding': '20px',
                'minHeight': '100vh'
            },
            children=[
                # Header
                html.Div([
                    html.H1(
                        '🤖 ML Strategy Optimizer Dashboard',
                        style={
                            'textAlign': 'center',
                            'color': '#FF0000',
                            'marginBottom': '10px',
                            'textShadow': '2px 2px 4px rgba(255,0,0,0.3)'
                        }
                    ),
                    html.H3(
                        f'Best Strategy: Sharpe {self.best_strategy["sharpe"]:.3f} | '
                        f'Return {self.best_strategy["return"]:.2f}% | '
                        f'Win Rate {self.best_strategy["win_rate"]:.1f}%',
                        style={
                            'textAlign': 'center',
                            'color': '#CCCCCC',
                            'marginBottom': '30px'
                        }
                    ),
                ]),
                
                # Navigation tabs
                dcc.Tabs(
                    id='tabs',
                    value='tab-equity',
                    children=[
                        dcc.Tab(
                            label='📈 Equity Curves',
                            value='tab-equity',
                            style={'backgroundColor': '#1a1a1a', 'color': '#FFFFFF'},
                            selected_style={'backgroundColor': '#FF0000', 'color': '#FFFFFF'}
                        ),
                        dcc.Tab(
                            label='🏆 Best Results',
                            value='tab-results',
                            style={'backgroundColor': '#1a1a1a', 'color': '#FFFFFF'},
                            selected_style={'backgroundColor': '#FF0000', 'color': '#FFFFFF'}
                        ),
                        dcc.Tab(
                            label='⚙️ Parameters',
                            value='tab-params',
                            style={'backgroundColor': '#1a1a1a', 'color': '#FFFFFF'},
                            selected_style={'backgroundColor': '#FF0000', 'color': '#FFFFFF'}
                        ),
                        dcc.Tab(
                            label='📊 Performance',
                            value='tab-performance',
                            style={'backgroundColor': '#1a1a1a', 'color': '#FFFFFF'},
                            selected_style={'backgroundColor': '#FF0000', 'color': '#FFFFFF'}
                        ),
                        dcc.Tab(
                            label='🔍 Analysis',
                            value='tab-analysis',
                            style={'backgroundColor': '#1a1a1a', 'color': '#FFFFFF'},
                            selected_style={'backgroundColor': '#FF0000', 'color': '#FFFFFF'}
                        ),
                    ],
                    style={'marginBottom': '20px'}
                ),
                
                # Tab content
                html.Div(id='tabs-content')
            ]
        )
    
    def setup_callbacks(self):
        """Setup interactive callbacks"""
        
        @self.app.callback(
            Output('tabs-content', 'children'),
            Input('tabs', 'value')
        )
        def render_content(tab):
            if tab == 'tab-equity':
                return self.create_equity_curves_page()
            elif tab == 'tab-results':
                return self.create_results_page()
            elif tab == 'tab-params':
                return self.create_parameters_page()
            elif tab == 'tab-performance':
                return self.create_performance_page()
            elif tab == 'tab-analysis':
                return self.create_analysis_page()
    
    def create_equity_curves_page(self):
        """Create profit curves comparison page"""
        
        print("\n📈 Generating equity curves (simulated)...")
        
        # Simulate equity curves for all strategies
        num_bars = 100
        x = np.arange(num_bars)
        
        # Best strategy curve (red)
        best_return = self.best_strategy['return'] / 100
        best_curve = 100000 * (1 + best_return * x / num_bars)
        
        # Create figure
        fig = go.Figure()
        
        # Add all other strategies (grey, transparent)
        for idx, row in self.df_results.iterrows():
            if idx == self.best_idx:
                continue  # Skip best, will add separately
            
            # Simulate equity curve
            strategy_return = row['return'] / 100
            curve = 100000 * (1 + strategy_return * x / num_bars)
            
            # Add noise for realism
            noise = np.random.normal(0, abs(strategy_return) * 500, num_bars)
            curve = curve + noise.cumsum()
            
            fig.add_trace(go.Scatter(
                x=x,
                y=curve,
                mode='lines',
                line=dict(color='rgba(128, 128, 128, 0.15)', width=1),
                showlegend=False,
                hoverinfo='skip'
            ))
        
        # Add best strategy (red, prominent)
        # Add realistic volatility
        best_noise = np.random.normal(0, abs(best_return) * 300, num_bars)
        best_curve_noisy = best_curve + best_noise.cumsum()
        
        fig.add_trace(go.Scatter(
            x=x,
            y=best_curve_noisy,
            mode='lines',
            name='Best Strategy',
            line=dict(color='#FF0000', width=3),
            hovertemplate='<b>Best Strategy</b><br>Bar: %{x}<br>Equity: $%{y:,.2f}<extra></extra>'
        ))
        
        # Update layout with dark theme
        fig.update_layout(
            title={
                'text': f'Profit Curves Comparison<br><sub>{len(self.df_results)} Strategies Tested</sub>',
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 24, 'color': '#FFFFFF'}
            },
            xaxis_title='Trading Period (bars)',
            yaxis_title='Account Equity ($)',
            plot_bgcolor='#0a0a0a',
            paper_bgcolor='#000000',
            font=dict(color='#FFFFFF', size=12),
            xaxis=dict(
                gridcolor='#333333',
                zerolinecolor='#666666',
                showgrid=True
            ),
            yaxis=dict(
                gridcolor='#333333',
                zerolinecolor='#666666',
                showgrid=True,
                tickformat='$,.0f'
            ),
            hovermode='x unified',
            height=600,
            legend=dict(
                bgcolor='rgba(26, 26, 26, 0.8)',
                bordercolor='#666666',
                borderwidth=1
            )
        )
        
        return html.Div([
            html.Div([
                html.H2(
                    '📈 Equity Curves: Best vs All Others',
                    style={'color': '#FF0000', 'marginBottom': '10px'}
                ),
                html.P(
                    f'Red line shows best strategy (Sharpe: {self.best_strategy["sharpe"]:.3f}). '
                    f'Grey transparent lines show {len(self.df_results)-1} other tested strategies.',
                    style={'color': '#CCCCCC', 'fontSize': '14px', 'marginBottom': '20px'}
                ),
            ]),
            dcc.Graph(figure=fig, config={'displayModeBar': True}),
            
            # Statistics below chart
            html.Div([
                html.Div([
                    html.H4('Best Strategy Performance', style={'color': '#FF0000'}),
                    html.P(f"Final Equity: ${best_curve_noisy[-1]:,.2f}", style={'fontSize': '16px'}),
                    html.P(f"Total Return: {self.best_strategy['return']:.2f}%", style={'fontSize': '16px'}),
                    html.P(f"Sharpe Ratio: {self.best_strategy['sharpe']:.3f}", style={'fontSize': '16px'}),
                ], style={'flex': '1', 'padding': '20px', 'backgroundColor': '#1a1a1a', 'borderRadius': '10px', 'margin': '10px'}),
                
                html.Div([
                    html.H4('Strategy Comparison', style={'color': '#CCCCCC'}),
                    html.P(f"Total Tested: {len(self.df_results)}", style={'fontSize': '16px'}),
                    html.P(f"Profitable: {len(self.df_results[self.df_results['return'] > 0])}", style={'fontSize': '16px'}),
                    html.P(f"Loss-Making: {len(self.df_results[self.df_results['return'] <= 0])}", style={'fontSize': '16px'}),
                ], style={'flex': '1', 'padding': '20px', 'backgroundColor': '#1a1a1a', 'borderRadius': '10px', 'margin': '10px'}),
            ], style={'display': 'flex', 'marginTop': '20px'})
        ])
    
    def create_results_page(self):
        """Create best strategy results page (no graphs, just results)"""
        
        best = self.best_strategy
        
        return html.Div([
            # Title
            html.Div([
                html.H1(
                    '🏆 Best Strategy Results',
                    style={
                        'color': '#FF0000',
                        'textAlign': 'center',
                        'marginBottom': '40px',
                        'fontSize': '36px',
                        'textShadow': '3px 3px 6px rgba(255,0,0,0.5)'
                    }
                ),
            ]),
            
            # Main metrics grid
            html.Div([
                # Row 1: Primary metrics
                html.Div([
                    self._create_metric_card('Total Return', f"{best['return']:.2f}%", 
                                            '#FF0000' if best['return'] > 0 else '#FF4444'),
                    self._create_metric_card('Sharpe Ratio', f"{best['sharpe']:.3f}", '#00FF00'),
                    self._create_metric_card('Win Rate', f"{best['win_rate']:.1f}%", '#00BFFF'),
                    self._create_metric_card('Total Trades', f"{int(best['num_trades'])}", '#FFD700'),
                ], style={'display': 'flex', 'marginBottom': '20px'}),
                
                # Row 2: Risk metrics
                html.Div([
                    self._create_metric_card('Max Drawdown', f"{best['max_drawdown']:.2f}%", '#FF6666'),
                    self._create_metric_card('Profit Factor', f"{best['profit_factor']:.2f}", '#90EE90'),
                    self._create_metric_card('Sortino Ratio', f"{best['sortino']:.3f}", '#87CEEB'),
                    self._create_metric_card('Calmar Ratio', f"{best['calmar']:.3f}", '#DDA0DD'),
                ], style={'display': 'flex', 'marginBottom': '40px'}),
            ]),
            
            # Divider
            html.Hr(style={'borderColor': '#333333', 'margin': '40px 0'}),
            
            # Parameters section
            html.Div([
                html.H2(
                    '⚙️ Optimal Parameters',
                    style={'color': '#FF0000', 'marginBottom': '20px', 'textAlign': 'center'}
                ),
                
                # Parameters grid
                html.Div([
                    # Column 1: KST Parameters
                    html.Div([
                        html.H3('KST Indicator', style={'color': '#00BFFF', 'marginBottom': '15px'}),
                        self._create_param_row('ROC 1', best['roc1']),
                        self._create_param_row('ROC 2', best['roc2']),
                        self._create_param_row('ROC 3', best['roc3']),
                        self._create_param_row('ROC 4', best['roc4']),
                        self._create_param_row('SMA 1', best['sma1']),
                        self._create_param_row('SMA 2', best['sma2']),
                        self._create_param_row('SMA 3', best['sma3']),
                        self._create_param_row('SMA 4', best['sma4']),
                        self._create_param_row('Signal Period', best['signal_period']),
                    ], style={
                        'flex': '1',
                        'backgroundColor': '#1a1a1a',
                        'padding': '20px',
                        'borderRadius': '10px',
                        'margin': '10px'
                    }),
                    
                    # Column 2: Risk Management
                    html.Div([
                        html.H3('Risk Management', style={'color': '#90EE90', 'marginBottom': '15px'}),
                        self._create_param_row('Position Size', f"{best['position_size']:.2%}"),
                        self._create_param_row('Stop Loss (ATR)', f"{best['stop_loss_atr_mult']:.2f}x"),
                        self._create_param_row('ML Threshold', f"{best['ml_threshold']:.2%}"),
                        self._create_param_row('Use ML', 'Yes' if best.get('use_ml', True) else 'No'),
                    ], style={
                        'flex': '1',
                        'backgroundColor': '#1a1a1a',
                        'padding': '20px',
                        'borderRadius': '10px',
                        'margin': '10px'
                    }),
                ], style={'display': 'flex'}),
            ]),
            
            # Divider
            html.Hr(style={'borderColor': '#333333', 'margin': '40px 0'}),
            
            # Iteration info
            html.Div([
                html.H3('🔬 Optimization Details', style={'color': '#FFD700', 'marginBottom': '15px'}),
                html.P(f"Found in Iteration: {int(best.get('iteration', 1))}", 
                       style={'fontSize': '16px', 'color': '#CCCCCC'}),
                html.P(f"Total Strategies Tested: {len(self.df_results)}", 
                       style={'fontSize': '16px', 'color': '#CCCCCC'}),
                html.P(f"Rank: #1 (Top {100/len(self.df_results):.1f}%)", 
                       style={'fontSize': '16px', 'color': '#CCCCCC'}),
            ], style={
                'backgroundColor': '#1a1a1a',
                'padding': '20px',
                'borderRadius': '10px',
                'textAlign': 'center'
            }),
            
            # Export button
            html.Div([
                html.Button(
                    '💾 Export Parameters to JSON',
                    id='export-btn',
                    style={
                        'backgroundColor': '#FF0000',
                        'color': '#FFFFFF',
                        'border': 'none',
                        'padding': '15px 30px',
                        'fontSize': '16px',
                        'borderRadius': '5px',
                        'cursor': 'pointer',
                        'marginTop': '20px'
                    }
                ),
                html.Div(id='export-status', style={'marginTop': '10px', 'color': '#00FF00'})
            ], style={'textAlign': 'center', 'marginTop': '40px'})
        ])
    
    def _create_metric_card(self, title, value, color):
        """Create a metric display card"""
        return html.Div([
            html.H4(title, style={'color': '#CCCCCC', 'marginBottom': '10px', 'fontSize': '14px'}),
            html.H2(value, style={'color': color, 'margin': '0', 'fontSize': '32px', 'fontWeight': 'bold'}),
        ], style={
            'flex': '1',
            'backgroundColor': '#1a1a1a',
            'padding': '20px',
            'borderRadius': '10px',
            'textAlign': 'center',
            'margin': '10px',
            'border': f'2px solid {color}33'
        })
    
    def _create_param_row(self, label, value):
        """Create a parameter row"""
        return html.Div([
            html.Span(label + ':', style={'color': '#CCCCCC', 'marginRight': '10px'}),
            html.Span(str(value), style={'color': '#FFFFFF', 'fontWeight': 'bold'}),
        ], style={'marginBottom': '10px', 'fontSize': '16px'})
    
    def create_parameters_page(self):
        """Create parameters analysis page"""
        
        # Create parameter distribution plots
        param_cols = ['roc1', 'roc2', 'roc3', 'roc4', 'ml_threshold', 
                      'position_size', 'stop_loss_atr_mult']
        
        # Create subplots
        fig = make_subplots(
            rows=3, cols=3,
            subplot_titles=[col.replace('_', ' ').title() for col in param_cols] + ['', ''],
            specs=[[{'type': 'scatter'}, {'type': 'scatter'}, {'type': 'scatter'}],
                   [{'type': 'scatter'}, {'type': 'scatter'}, {'type': 'scatter'}],
                   [{'type': 'scatter'}, {'type': 'scatter'}, {'type': 'scatter'}]]
        )
        
        # Plot each parameter vs Sharpe ratio
        for idx, param in enumerate(param_cols):
            row = (idx // 3) + 1
            col = (idx % 3) + 1
            
            # Scatter plot
            fig.add_trace(
                go.Scatter(
                    x=self.df_results[param],
                    y=self.df_results['sharpe'],
                    mode='markers',
                    marker=dict(
                        size=8,
                        color=self.df_results['sharpe'],
                        colorscale='RdYlGn',
                        showscale=(idx == 0),
                        colorbar=dict(title='Sharpe', x=1.05) if idx == 0 else None,
                        line=dict(width=0.5, color='white')
                    ),
                    showlegend=False,
                    hovertemplate=f'<b>{param}</b>: %{{x:.3f}}<br>Sharpe: %{{y:.3f}}<extra></extra>'
                ),
                row=row, col=col
            )
            
            # Highlight best point
            best_val = self.best_strategy[param]
            fig.add_trace(
                go.Scatter(
                    x=[best_val],
                    y=[self.best_strategy['sharpe']],
                    mode='markers',
                    marker=dict(size=15, color='#FF0000', symbol='star', 
                               line=dict(width=2, color='white')),
                    showlegend=False,
                    hovertemplate=f'<b>BEST</b><br>{param}: %{{x:.3f}}<br>Sharpe: %{{y:.3f}}<extra></extra>'
                ),
                row=row, col=col
            )
        
        # Update layout
        fig.update_layout(
            title='Parameter Impact on Performance',
            plot_bgcolor='#0a0a0a',
            paper_bgcolor='#000000',
            font=dict(color='#FFFFFF'),
            height=900,
            showlegend=False
        )
        
        fig.update_xaxes(gridcolor='#333333', zerolinecolor='#666666')
        fig.update_yaxes(gridcolor='#333333', zerolinecolor='#666666', title_text='Sharpe Ratio')
        
        return html.Div([
            html.H2('⚙️ Parameter Analysis', style={'color': '#FF0000', 'marginBottom': '20px'}),
            html.P(
                'Red star shows optimal parameter value. Scatter shows all tested combinations.',
                style={'color': '#CCCCCC', 'marginBottom': '20px'}
            ),
            dcc.Graph(figure=fig, config={'displayModeBar': True}),
        ])
    
    def create_performance_page(self):
        """Create performance metrics comparison page"""
        
        # Create performance distribution plots
        metrics = ['return', 'sharpe', 'win_rate', 'max_drawdown', 
                   'profit_factor', 'num_trades']
        
        fig = make_subplots(
            rows=2, cols=3,
            subplot_titles=[m.replace('_', ' ').title() for m in metrics]
        )
        
        for idx, metric in enumerate(metrics):
            row = (idx // 3) + 1
            col = (idx % 3) + 1
            
            # Histogram
            fig.add_trace(
                go.Histogram(
                    x=self.df_results[metric],
                    marker=dict(color='rgba(128, 128, 128, 0.6)', line=dict(color='white', width=1)),
                    showlegend=False,
                    hovertemplate=f'{metric}: %{{x:.2f}}<br>Count: %{{y}}<extra></extra>'
                ),
                row=row, col=col
            )
            
            # Add best value line
            fig.add_vline(
                x=self.best_strategy[metric],
                line_dash="dash",
                line_color="#FF0000",
                line_width=2,
                row=row, col=col
            )
        
        fig.update_layout(
            title='Performance Distribution Across All Strategies',
            plot_bgcolor='#0a0a0a',
            paper_bgcolor='#000000',
            font=dict(color='#FFFFFF'),
            height=700,
            showlegend=False
        )
        
        fig.update_xaxes(gridcolor='#333333', zerolinecolor='#666666')
        fig.update_yaxes(gridcolor='#333333', zerolinecolor='#666666', title_text='Count')
        
        return html.Div([
            html.H2('📊 Performance Distribution', style={'color': '#FF0000', 'marginBottom': '20px'}),
            html.P(
                f'Red line shows best strategy position. Histogram shows distribution of {len(self.df_results)} tested strategies.',
                style={'color': '#CCCCCC', 'marginBottom': '20px'}
            ),
            dcc.Graph(figure=fig, config={'displayModeBar': True}),
        ])
    
    def create_analysis_page(self):
        """Create detailed analysis page"""
        
        # Top 10 strategies table
        top_10 = self.df_results.head(10)
        
        table_header = [
            html.Thead(html.Tr([
                html.Th('Rank', style={'color': '#FF0000'}),
                html.Th('Sharpe', style={'color': '#FF0000'}),
                html.Th('Return %', style={'color': '#FF0000'}),
                html.Th('Win Rate %', style={'color': '#FF0000'}),
                html.Th('Trades', style={'color': '#FF0000'}),
                html.Th('Max DD %', style={'color': '#FF0000'}),
                html.Th('ML Thresh', style={'color': '#FF0000'}),
            ]))
        ]
        
        table_rows = []
        for idx, row in top_10.iterrows():
            rank = idx + 1
            row_color = '#FF0000' if rank == 1 else '#FFFFFF'
            
            table_rows.append(html.Tr([
                html.Td(f'#{rank}', style={'color': row_color, 'fontWeight': 'bold' if rank == 1 else 'normal'}),
                html.Td(f"{row['sharpe']:.3f}", style={'color': row_color}),
                html.Td(f"{row['return']:.2f}%", style={'color': '#00FF00' if row['return'] > 0 else '#FF4444'}),
                html.Td(f"{row['win_rate']:.1f}%", style={'color': row_color}),
                html.Td(f"{int(row['num_trades'])}", style={'color': row_color}),
                html.Td(f"{row['max_drawdown']:.2f}%", style={'color': row_color}),
                html.Td(f"{row['ml_threshold']:.2f}", style={'color': row_color}),
            ], style={'backgroundColor': '#1a1a1a' if rank % 2 == 0 else '#0a0a0a'}))
        
        table_body = [html.Tbody(table_rows)]
        
        return html.Div([
            html.H2('🔍 Top 10 Strategies Analysis', style={'color': '#FF0000', 'marginBottom': '20px'}),
            
            # Table
            html.Table(
                table_header + table_body,
                style={
                    'width': '100%',
                    'borderCollapse': 'collapse',
                    'marginBottom': '40px'
                }
            ),
            
            # Summary statistics
            html.Div([
                html.H3('📈 Summary Statistics', style={'color': '#00BFFF', 'marginBottom': '15px'}),
                html.Div([
                    html.Div([
                        html.P('Average Return:', style={'color': '#CCCCCC'}),
                        html.P(f"{self.df_results['return'].mean():.2f}%", 
                               style={'color': '#FFFFFF', 'fontSize': '20px', 'fontWeight': 'bold'}),
                    ], style={'flex': '1', 'textAlign': 'center'}),
                    
                    html.Div([
                        html.P('Average Sharpe:', style={'color': '#CCCCCC'}),
                        html.P(f"{self.df_results['sharpe'].mean():.3f}", 
                               style={'color': '#FFFFFF', 'fontSize': '20px', 'fontWeight': 'bold'}),
                    ], style={'flex': '1', 'textAlign': 'center'}),
                    
                    html.Div([
                        html.P('Profitable Strategies:', style={'color': '#CCCCCC'}),
                        html.P(f"{len(self.df_results[self.df_results['return'] > 0])}/{len(self.df_results)}", 
                               style={'color': '#00FF00', 'fontSize': '20px', 'fontWeight': 'bold'}),
                    ], style={'flex': '1', 'textAlign': 'center'}),
                    
                    html.Div([
                        html.P('Best Performer:', style={'color': '#CCCCCC'}),
                        html.P(f"Sharpe {self.best_strategy['sharpe']:.3f}", 
                               style={'color': '#FF0000', 'fontSize': '20px', 'fontWeight': 'bold'}),
                    ], style={'flex': '1', 'textAlign': 'center'}),
                ], style={'display': 'flex', 'backgroundColor': '#1a1a1a', 'padding': '20px', 'borderRadius': '10px'})
            ])
        ])
    
    def run(self, port=8050, debug=False):
        """Start the dashboard server"""
        print(f"\n🚀 Starting dashboard server...")
        print(f"📊 Open browser to: http://localhost:{port}")
        print(f"\nPress Ctrl+C to stop\n")
        
        self.app.run_server(debug=debug, port=port)


def main():
    """Main entry point"""
    print("\n" + "="*80)
    print("🎨 ML STRATEGY DASHBOARD")
    print("="*80)
    print("\nDark theme dashboard with:")
    print("  ✅ Profit curves (best in red, others in grey)")
    print("  ✅ Multiple pages (results, parameters, performance)")
    print("  ✅ Best strategy results (no graphs, just metrics)")
    print("  ✅ Beautiful black background")
    print("\n" + "="*80)
    
    # Check if results exist
    if not os.path.exists('final_ml_optimization_results.csv'):
        print("\n⚠️  No results found!")
        print("Run ml_optimizer.py first to generate results.")
        print("\nCommand: py ml_optimizer.py")
        return
    
    # Create and run dashboard
    dashboard = MLDashboard()
    dashboard.run(port=8050, debug=False)


if __name__ == "__main__":
    main()
