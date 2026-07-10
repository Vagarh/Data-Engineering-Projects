import json
import pytest
from unittest.mock import MagicMock, patch
import pandas as pd
import datetime

# Import the functions to test
from e2e_open_data_pipeline.dags.public_data_etl import extract_data, transform_data, load_data


@pytest.fixture
def mock_kwargs():
    ti_mock = MagicMock()
    return {'ti': ti_mock}


@patch('requests.get')
def test_extract_data(mock_get, mock_kwargs):
    # Mock API response
    mock_response = MagicMock()
    mock_response.json.return_value = [
        {'fecha': '2023-01-01T00:00:00.000', 'latitud': '6.2', 'longitud': '-75.5'}]
    mock_get.return_value = mock_response

    extract_data(**mock_kwargs)

    # Verify xcom_push was called with the correct data
    mock_kwargs['ti'].xcom_push.assert_called_once()
    args, kwargs = mock_kwargs['ti'].xcom_push.call_args
    assert kwargs['key'] == 'raw_data'
    assert json.loads(kwargs['value']) == [
        {'fecha': '2023-01-01T00:00:00.000', 'latitud': '6.2', 'longitud': '-75.5'}]


def test_transform_data(mock_kwargs):
    # Mock xcom_pull
    raw_data = [{'fecha': '2023-01-01T00:00:00.000', 'hora': '10:00:00',
                 'latitud': '6.2', 'longitud': '-75.5', 'gravedad': 'HERIDO'}]
    mock_kwargs['ti'].xcom_pull.return_value = json.dumps(raw_data)

    transform_data(**mock_kwargs)

    # Verify xcom_push
    mock_kwargs['ti'].xcom_push.assert_called_once()
    args, kwargs = mock_kwargs['ti'].xcom_push.call_args
    assert kwargs['key'] == 'clean_data'

    clean_data = json.loads(kwargs['value'])
    assert len(clean_data) == 1
    assert clean_data[0]['fecha_accidente'] == '2023-01-01'
    assert clean_data[0]['hora_accidente'] == '10:00:00'
    assert clean_data[0]['latitud'] == 6.2
    assert clean_data[0]['longitud'] == -75.5
    assert clean_data[0]['gravedad_accidente'] == 'HERIDO'


@patch('e2e_open_data_pipeline.dags.public_data_etl.PostgresHook')
@patch('psycopg2.extras.execute_values')
def test_load_data(mock_execute_values, mock_postgres_hook, mock_kwargs):
    # Mock xcom_pull
    clean_data = [{
        'fecha_accidente': '2023-01-01',
        'hora_accidente': '10:00:00',
        'gravedad_accidente': 'HERIDO',
        'clase_accidente': 'CHOQUE',
        'lugar_accidente': 'CALLE 1',
        'comuna': 'CANDELARIA',
        'barrio': 'CENTRO',
        'latitud': 6.2,
        'longitud': -75.5
    }]
    mock_kwargs['ti'].xcom_pull.return_value = json.dumps(clean_data)

    # Setup mock PostgresHook
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value = mock_cursor
    mock_postgres_hook.return_value.get_conn.return_value = mock_conn

    load_data(**mock_kwargs)

    # Verify execution
    mock_postgres_hook.assert_called_once_with(postgres_conn_id='dw_postgres')
    mock_execute_values.assert_called_once()

    args, kwargs = mock_execute_values.call_args
    assert args[0] == mock_cursor
    # Check the actual values passed in the rows list
    rows_passed = args[2]
    assert len(rows_passed) == 1
    assert rows_passed[0] == (
        '2023-01-01', '10:00:00', 'HERIDO', 'CHOQUE', 'CALLE 1', 'CANDELARIA', 'CENTRO', 6.2, -75.5
    )

    mock_conn.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()
