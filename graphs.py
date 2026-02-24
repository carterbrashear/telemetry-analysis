import numpy as np
import plotly.express as px

def power_graph(data):
    data['Power'] = (data['DC_LINK_VOLTAGE'] * data['DC_BUS_CURRENT']) / 100000
    fig = px.line(
        data,
        y=['Power'],
        title="Power Usage",
        color_discrete_map={
            'Power': '#1f77b4'
        }
    )
    fig.update_layout(
        xaxis_title="Time",
        yaxis_title="Power (kW)"
    )
    return fig

def torque_graph(data):
    # Plot commanded torque graph
    data['Commanded Torque'] = ((0.257 * data['Throttle_Pot1']) - 23).clip(lower=0, upper=100) * 2.3
    fig = px.line(
        data,
        y=['Commanded Torque'],
        title='Commanded Torque',
        color_discrete_map={
            'Commanded Torque': '#1f77b4'
        }
    )
    fig.update_layout(
        xaxis_title="Time",
        yaxis_title="Commanded Torque (Nm)"
    )
    return fig

def torque_limit_graph(data):
    # Plot calculated torque limit
    data['Torque Limit'] = 70000 / (data['INV_Motor_Speed'] * (2 * np.pi / 60))
    data.loc[data['Torque Limit'] > 500, 'Torque Limit'] = np.nan
    data.loc[data['Torque Limit'] <= 0, 'Torque Limit'] = np.nan
    fig = px.line(
        data,
        y=['Torque Limit'],
        title='Calculated Torque Limit',
        color_discrete_map={
            'Torque Limit': '#1f77b4'
        }
    )
    fig.update_layout(
        xaxis_title="Time",
        yaxis_title="Torque Limit (Nm)"
    )
    return fig

def torque_with_limit(data):
    # Plot commanded torque with limit applied
    data['Final Torque'] = data['Commanded Torque'].clip(upper=data['Torque Limit'])
    data['Limited Segment'] = np.where(
        data['Commanded Torque'] > data['Torque Limit'],
        data['Final Torque'],
        np.nan
    )
    fig = px.line(
        data,
        y=['Final Torque', 'Limited Segment'],
        title='Motor Torque with Limit Highlighted',
        color_discrete_map={
            'Final Torque': '#1f77b4',
            'Limited Segment': '#d62728'
        }
    )
    fig.update_layout(
        xaxis_title="Time",
        yaxis_title="Torque Limit (Nm)"
    )
    return fig
