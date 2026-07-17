import json
import pytest
from unittest.mock import patch, MagicMock

# Import the load_data task from the DAG
from e2e_open_data_pipeline.dags.public_data_etl import load_data

@patch('e2e_open_data_pipeline.dags.public_data_etl.PostgresHook')
@patch('psycopg2.extras.execute_values')
def test_load_data_optimization(mock_execute_values, mock_postgres_hook):
    """
    Test that the load_data task iterates over the list of dictionaries correctly
    after removing df.iterrows()
    """
    # Setup mock PostgresHook
    mock_hook_instance = MagicMock()
    mock_postgres_hook.return_value = mock_hook_instance
    mock_conn = MagicMock()
    mock_hook_instance.get_conn.return_value = mock_conn
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    # Setup mock XCom data
    mock_data = [
        {
            'fecha_accidente': '2023-01-01',
            'hora_accidente': '12:00:00',
            'gravedad_accidente': 'HERIDO',
            'clase_accidente': 'CHOQUE',
            'lugar_accidente': 'CR 12',
            'comuna': 'COMUNA 1',
            'barrio': 'BARRIO 1',
            'latitud': 6.2,
            'longitud': -75.5
        },
        {
            'fecha_accidente': '2023-01-02',
            'hora_accidente': '13:00:00',
            'gravedad_accidente': 'SOLO DAÑOS',
            'clase_accidente': 'ATROPELLO',
            'lugar_accidente': 'CR 13',
            'comuna': 'COMUNA 2',
            'barrio': 'BARRIO 2',
            'latitud': 6.3,
            'longitud': -75.4
        }
    ]
    mock_ti = MagicMock()
    mock_ti.xcom_pull.return_value = json.dumps(mock_data)

    # Call the function
    load_data(ti=mock_ti)

    # Assertions
    mock_ti.xcom_pull.assert_called_once_with(key='clean_data', task_ids='transform_task')
    mock_postgres_hook.assert_called_once_with(postgres_conn_id='dw_postgres')

    # Check that execute_values was called with the correct rows
    assert mock_execute_values.call_count == 1
    call_args = mock_execute_values.call_args
    # call_args[0] contains positional arguments: (cursor, query, args)
    passed_cursor = call_args[0][0]
    passed_query = call_args[0][1]
    passed_rows = call_args[0][2]

    assert passed_cursor == mock_cursor
    assert "INSERT INTO public.accidentes_transito" in passed_query

    # Assert rows match exactly what we expect from the mock data
    expected_rows = [
        ('2023-01-01', '12:00:00', 'HERIDO', 'CHOQUE', 'CR 12', 'COMUNA 1', 'BARRIO 1', 6.2, -75.5),
        ('2023-01-02', '13:00:00', 'SOLO DAÑOS', 'ATROPELLO', 'CR 13', 'COMUNA 2', 'BARRIO 2', 6.3, -75.4)
    ]
    assert passed_rows == expected_rows
