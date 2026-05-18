from __future__ import annotations

import os
from typing import Dict, List

import pandas as pd

from src.analysis.matplotlib_charts import MatplotlibCharts
from src.analysis.pandas_analysis import PandasAnalysis
from src.database.db import initialize_db
from src.database.repository import SimulationRepository
from src.factory.propagation_factory import PropagationFactory
from src.reports.pdf_generator import PDFGenerator
from src.simulations.simulation_service import SimulationParams, SimulationService


def _prompt_float(label: str) -> float:
	"""Prompt a float value from CLI with basic validation."""
	while True:
		raw = input(f"{label}: ").strip()
		try:
			return float(raw)
		except ValueError:
			print("Numero invalido. Intente de nuevo.")


def _prompt_positive(label: str) -> float:
	"""Prompt a positive float value."""
	while True:
		value = _prompt_float(label)
		if value > 0:
			return value
		print("El valor debe ser positivo.")


def _prompt_text(label: str, default: str) -> str:
	"""Prompt a text value with a default."""
	raw = input(f"{label} [{default}]: ").strip()
	return raw if raw else default


def _prompt_model_name() -> str:
	"""Prompt for a propagation model name."""
	options = {
		"1": "free_space",
		"2": "okumura",
		"3": "cost231",
	}
	prompt = "Modelo (1=free_space, 2=okumura, 3=cost231)"
	while True:
		raw = _prompt_text(prompt, "free_space").strip().lower()
		model_name = options.get(raw, raw)
		try:
			PropagationFactory().create(model_name)
			return model_name
		except ValueError as exc:
			print(f"Modelo invalido: {exc}")


def _collect_common_params() -> Dict[str, float | str]:
	"""Collect common simulation inputs from CLI."""
	return {
		"frequency_mhz": _prompt_positive("Frecuencia MHz"),
		"tx_power_dbm": _prompt_float("Potencia TX dBm"),
		"noise_density_dbm_hz": _prompt_float("Densidad de ruido dBm/Hz"),
		"bandwidth_hz": _prompt_positive("Ancho de banda Hz"),
		"environment": _prompt_text("Entorno (urban/suburban/rural)", "urban"),
		"hb_m": _prompt_positive("Altura base hb (m)"),
		"hm_m": _prompt_positive("Altura movil hm (m)"),
	}


def _prompt_distances() -> List[float]:
	"""Prompt a list of distances in km for batch simulations."""
	while True:
		raw = _prompt_text("Distancias km (separadas por coma)", "0.5,1,2,5,10")
		values: List[float] = []
		for item in raw.split(","):
			item = item.strip()
			if not item:
				continue
			try:
				val = float(item)
			except ValueError:
				print(f"Distancia invalida: {item}")
				values = []
				break
			if val <= 0:
				print(f"Distancia debe ser positiva: {val}")
				values = []
				break
			values.append(val)
		if values:
			return values
		print("Ingrese al menos una distancia valida.")


def _print_results(result: Dict[str, float | str], sim_id: int | None = None) -> None:
	"""Print simulation results to the console."""
	print("\nResultados")
	if sim_id is not None:
		print(f"ID de simulacion: {sim_id}")
	print(f"Path Loss (dB): {result['path_loss_db']:.3f}")
	print(f"SNR (dB): {result['snr_db']:.3f}")
	print(f"BER: {result['ber']:.3e}")
	print(f"Capacidad (bps): {result['capacity_bps']:.3e}")


def run_single_simulation(repo: SimulationRepository) -> None:
	"""Run a single simulation and persist results."""
	model_name = _prompt_model_name()
	model = PropagationFactory().create(model_name)
	common = _collect_common_params()
	params = SimulationParams(
		model_name=model_name,
		frequency_mhz=float(common["frequency_mhz"]),
		distance_km=_prompt_positive("Distancia km"),
		tx_power_dbm=float(common["tx_power_dbm"]),
		noise_density_dbm_hz=float(common["noise_density_dbm_hz"]),
		bandwidth_hz=float(common["bandwidth_hz"]),
		environment=str(common["environment"]),
		hb_m=float(common["hb_m"]),
		hm_m=float(common["hm_m"]),
	)

	service = SimulationService(model)
	result = service.run(params)
	sim_id = repo.save_simulation(result)

	_print_results(result, sim_id)


def run_batch_simulation(repo: SimulationRepository) -> None:
	"""Run a batch of simulations for multiple distances."""
	model_name = _prompt_model_name()
	model = PropagationFactory().create(model_name)
	common = _collect_common_params()
	distances = _prompt_distances()

	params_list: List[SimulationParams] = []
	for d_km in distances:
		params_list.append(
			SimulationParams(
				model_name=model_name,
				frequency_mhz=float(common["frequency_mhz"]),
				distance_km=d_km,
				tx_power_dbm=float(common["tx_power_dbm"]),
				noise_density_dbm_hz=float(common["noise_density_dbm_hz"]),
				bandwidth_hz=float(common["bandwidth_hz"]),
				environment=str(common["environment"]),
				hb_m=float(common["hb_m"]),
				hm_m=float(common["hm_m"]),
			)
		)

	analysis = PandasAnalysis()
	service = SimulationService(model)
	df = analysis.run_batch(params_list, service)

	for _, row in df.iterrows():
		repo.save_simulation(row.to_dict())

	print("\nBatch completado:")
	print(df[["distance_km", "path_loss_db", "snr_db", "ber", "capacity_bps"]])


def compare_models(repo: SimulationRepository) -> None:
	"""Compare propagation models for a shared parameter set."""
	factory = PropagationFactory()
	model_names = ["free_space", "okumura", "cost231"]
	common = _collect_common_params()
	distance_km = _prompt_positive("Distancia km")

	print("\nComparacion de modelos:")
	for name in model_names:
		model = factory.create(name)
		service = SimulationService(model)
		result = service.run(
			SimulationParams(
				model_name=name,
				frequency_mhz=float(common["frequency_mhz"]),
				distance_km=distance_km,
				tx_power_dbm=float(common["tx_power_dbm"]),
				noise_density_dbm_hz=float(common["noise_density_dbm_hz"]),
				bandwidth_hz=float(common["bandwidth_hz"]),
				environment=str(common["environment"]),
				hb_m=float(common["hb_m"]),
				hm_m=float(common["hm_m"]),
			)
		)
		repo.save_simulation(result)
		print(
			f"{name:10s} | Loss {result['path_loss_db']:.2f} dB | "
			f"SNR {result['snr_db']:.2f} dB | BER {result['ber']:.3e} | "
			f"Capacity {result['capacity_bps']:.3e} bps"
		)


def generate_charts(repo: SimulationRepository) -> List[str]:
	"""Generate charts from stored simulations."""
	sims = repo.get_all_simulations()
	if not sims:
		print("No hay simulaciones.")
		return []

	df = pd.DataFrame.from_records(sims)
	charts = MatplotlibCharts()

	paths = []
	paths.append(charts.ber_vs_snr(df))
	paths.append(charts.capacity_vs_distance(df))
	paths.append(charts.path_loss_vs_distance(df))

	model_dfs = {
		name: group.sort_values("distance_km")
		for name, group in df.groupby("model")
	}
	paths.append(charts.coverage_comparison(model_dfs))
	print("Graficas guardadas en diagrams/")
	return paths


def view_history(repo: SimulationRepository) -> None:
	"""Print simulation history table."""
	sims = repo.get_all_simulations()
	if not sims:
		print("No hay simulaciones.")
		return

	df = pd.DataFrame.from_records(sims)
	print(df[["id", "model", "frequency_mhz", "distance_km", "snr_db", "ber"]])


def export_csv(repo: SimulationRepository) -> None:
	"""Export all simulations to CSV."""
	sims = repo.get_all_simulations()
	if not sims:
		print("No hay simulaciones.")
		return

	df = pd.DataFrame.from_records(sims)
	output_path = os.path.join("analysis", "simulation_export.csv")
	os.makedirs(os.path.dirname(output_path), exist_ok=True)

	analysis = PandasAnalysis()
	analysis.export_csv(df, output_path)
	print(f"CSV exportado a {output_path}")


def generate_pdf_report(repo: SimulationRepository) -> None:
	"""Generate a PDF report including charts and statistics."""
	sims = repo.get_all_simulations()
	if not sims:
		print("No hay simulaciones.")
		return

	df = pd.DataFrame.from_records(sims)
	analysis = PandasAnalysis()
	stats_df = analysis.statistics(df)
	summary_stats = [
		{
			"metric": idx,
			"mean": row["mean"],
			"min": row["min"],
			"max": row["max"],
		}
		for idx, row in stats_df.iterrows()
	]

	chart_paths = generate_charts(repo)

	os.makedirs("reports", exist_ok=True)
	output_path = os.path.join("reports", "simulation_report.pdf")
	PDFGenerator().generate(
		output_path,
		"Reporte simulador",
		summary_stats,
		sims,
		chart_paths,
	)
	print(f"Reporte PDF generado: {output_path}")


def main() -> None:
	"""CLI entry point for the simulator."""
	initialize_db()
	repo = SimulationRepository()

	options = {
		"1": run_single_simulation,
		"2": run_batch_simulation,
		"3": compare_models,
		"4": lambda r: generate_charts(r),
		"5": view_history,
		"6": export_csv,
		"7": generate_pdf_report,
	}

	while True:
		print("\nWireless Link Simulator")
		print("1. Ejecutar simulacion individual")
		print("2. Ejecutar simulacion batch")
		print("3. Comparar modelos de propagacion")
		print("4. Generar graficas")
		print("5. Ver historial de simulaciones")
		print("6. Exportar analisis CSV")
		print("7. Generar reporte PDF")
		print("8. Salir")

		choice = input("Seleccione una opcion: ").strip()
		if choice == "8":
			print("Adios.")
			break

		action = options.get(choice)
		if not action:
			print("Opcion invalida.")
			continue

		try:
			action(repo)
		except Exception as exc:
			print(f"Error: {exc}")


if __name__ == "__main__":
	main()
