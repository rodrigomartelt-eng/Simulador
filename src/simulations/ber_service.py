from __future__ import annotations

import math


class BERService:
    """Service for BER calculation."""
    @staticmethod
    def calculate_ber(snr_db: float) -> float:
        """Calculate BER using a simplified BPSK approximation.

        Args:
            snr_db: Signal-to-noise ratio in dB.

        Returns:
            Bit error rate in the range [0, 1].
        """
        snr_linear = max(10.0 ** (snr_db / 10.0), 1e-12)
        ber = 0.5 * math.erfc(math.sqrt(snr_linear))
        return max(0.0, min(1.0, float(ber)))