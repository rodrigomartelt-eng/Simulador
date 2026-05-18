from __future__ import annotations

from typing import List, Dict, Any

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
	SimpleDocTemplate,
	Paragraph,
	Spacer,
	Table,
	TableStyle,
	Image,
)


class PDFGenerator:
	"""Generate PDF reports from simulation results."""
	def generate(
		self,
		output_path: str,
		title: str,
		summary_stats: List[Dict[str, Any]],
		simulations: List[Dict[str, Any]],
		chart_paths: List[str],
	) -> None:
		"""Build and save a PDF report.

		Args:
			output_path: Destination PDF path.
			title: Report title.
			summary_stats: Summary statistics rows.
			simulations: Simulation rows.
			chart_paths: Paths to PNG charts.
		"""
		doc = SimpleDocTemplate(output_path, pagesize=letter)
		styles = getSampleStyleSheet()
		story = [Paragraph(title, styles["Title"]), Spacer(1, 12)]

		if summary_stats:
			story.append(Paragraph("Summary Statistics", styles["Heading2"]))
			stats_table = Table(
				[["Metric", "Mean", "Min", "Max"]]
				+ [
					[
						row["metric"],
						f"{row['mean']:.4g}",
						f"{row['min']:.4g}",
						f"{row['max']:.4g}",
					]
					for row in summary_stats
				]
			)
			stats_table.setStyle(
				TableStyle(
					[
						("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
						("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
					]
				)
			)
			story.extend([stats_table, Spacer(1, 12)])

		if simulations:
			story.append(Paragraph("Recent Simulations", styles["Heading2"]))
			header = [
				"ID",
				"Model",
				"Freq (MHz)",
				"Dist (km)",
				"SNR (dB)",
				"BER",
				"Capacity (bps)",
			]
			rows = [header]
			for sim in simulations[:15]:
				rows.append(
					[
						sim["id"],
						sim["model"],
						f"{sim['frequency_mhz']:.2f}",
						f"{sim['distance_km']:.2f}",
						f"{sim['snr_db']:.2f}",
						f"{sim['ber']:.3e}",
						f"{sim['capacity_bps']:.3e}",
					]
				)

			sim_table = Table(rows)
			sim_table.setStyle(
				TableStyle(
					[
						("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
						("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
					]
				)
			)
			story.extend([sim_table, Spacer(1, 12)])

		for chart_path in chart_paths:
			story.append(Image(chart_path, width=500, height=300))
			story.append(Spacer(1, 12))

		doc.build(story)
