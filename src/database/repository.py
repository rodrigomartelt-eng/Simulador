from __future__ import annotations

from typing import Any, Dict, List, Optional

from src.database.db import get_connection


class SimulationRepository:
	"""Repository for persisting and retrieving simulation records."""
	def save_simulation(self, data: Dict[str, Any]) -> int:
		"""Insert a simulation record and return its database id.

		Args:
			data: Simulation data dictionary.

		Returns:
			Inserted row id.
		"""
		query = """
		INSERT INTO simulations (
			model,
			frequency_mhz,
			distance_km,
			tx_power_dbm,
			noise_density_dbm_hz,
			bandwidth_hz,
			environment,
			hb_m,
			hm_m,
			path_loss_db,
			snr_db,
			ber,
			capacity_bps,
			created_at
		) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
		"""

		values = (
			data["model"],
			data["frequency_mhz"],
			data["distance_km"],
			data["tx_power_dbm"],
			data["noise_density_dbm_hz"],
			data["bandwidth_hz"],
			data["environment"],
			data["hb_m"],
			data["hm_m"],
			data["path_loss_db"],
			data["snr_db"],
			data["ber"],
			data["capacity_bps"],
			data["created_at"],
		)

		with get_connection() as conn:
			cur = conn.execute(query, values)
			conn.commit()
			return int(cur.lastrowid)

	def get_all_simulations(self) -> List[Dict[str, Any]]:
		"""Return all simulations ordered by most recent first.

		Returns:
			List of simulation dictionaries.
		"""
		query = "SELECT * FROM simulations ORDER BY id DESC;"
		with get_connection() as conn:
			rows = conn.execute(query).fetchall()
		return [dict(row) for row in rows]

	def get_simulation_by_id(self, sim_id: int) -> Optional[Dict[str, Any]]:
		"""Return a simulation by id or None if missing.

		Args:
			sim_id: Simulation id.

		Returns:
			Simulation dictionary or None.
		"""
		query = "SELECT * FROM simulations WHERE id = ?;"
		with get_connection() as conn:
			row = conn.execute(query, (sim_id,)).fetchone()
		return dict(row) if row else None
