from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from typing import Iterator


def get_db_path() -> str:
	"""Return the absolute path to the SQLite database file.

	Returns:
		Absolute path to the database.
	"""
	root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
	db_dir = os.path.join(root, "database")
	os.makedirs(db_dir, exist_ok=True)
	return os.path.join(db_dir, "simulations.db")


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
	"""Yield a SQLite connection and ensure it is closed.

	Yields:
		SQLite connection with row factory enabled.
	"""
	conn = sqlite3.connect(get_db_path())
	conn.row_factory = sqlite3.Row
	try:
		yield conn
	finally:
		conn.close()


def initialize_db() -> None:
	"""Create database schema if it does not exist."""
	schema = """
	CREATE TABLE IF NOT EXISTS simulations (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		model TEXT NOT NULL,
		frequency_mhz REAL NOT NULL,
		distance_km REAL NOT NULL,
		tx_power_dbm REAL NOT NULL,
		noise_density_dbm_hz REAL NOT NULL,
		bandwidth_hz REAL NOT NULL,
		environment TEXT NOT NULL,
		hb_m REAL NOT NULL,
		hm_m REAL NOT NULL,
		path_loss_db REAL NOT NULL,
		snr_db REAL NOT NULL,
		ber REAL NOT NULL,
		capacity_bps REAL NOT NULL,
		created_at TEXT NOT NULL
	);
	"""

	with get_connection() as conn:
		conn.execute(schema)
		conn.commit()
