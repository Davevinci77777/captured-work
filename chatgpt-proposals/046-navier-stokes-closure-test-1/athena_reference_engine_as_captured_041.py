"""
================================================================================
ATHENA: ANALYTIC TESTING & HARMONIC EPISTEMIC NULL ARCHITECTURE
Complete Execution & Verification Engine — Reference Standard
Author: David Frank Hall (DaveVinci)
================================================================================
"""

import hashlib
import json
import math
import platform
import sys
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, Any, Optional, Tuple


# ==============================================================================
# 1. ENVIRONMENT & RUNTIME PROVENANCE
# ==============================================================================

def capture_runtime_fingerprint() -> Dict[str, str]:
    """Capture runtime information used for execution provenance."""
    return {
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "processor": platform.processor(),
        "audit_engine": "ATHENA-Reference-Core-v2",
        "solver": "classical-RK4",
    }


# ==============================================================================
# 2. ATHENA LEDGER SCHEMA
# ==============================================================================

VALID_LEDGER_STATES = {
    "UNEXECUTED",
    "PASS",
    "FAIL",
    "INVALID",
}


@dataclass
class ATHENARecord:
    test_id: str
    framework_version: str
    run_timestamp_utc: str
    parameters: Dict[str, Any]
    environment: Dict[str, str]

    execution_status: str = "UNEXECUTED"
    provenance_status: str = "DECLARED"
    scientific_status: str = "NOT_ESTABLISHED"
    athena_ledger_state: str = "UNEXECUTED"
    raw_numerical_output: Optional[Dict[str, Any]] = None
    source_code_hash: Optional[str] = None
    manifest_hash: Optional[str] = None


# ==============================================================================
# 3. NUMERICAL KERNEL
# ==============================================================================

class ModulusInvariantKernel:

    def __init__(
        self,
        steps: int = 4096,
        tau_max: float = 100.0,
        m_phi: float = 1.2450,
        gamma_0: float = 0.1,
    ):
        if not isinstance(steps, int) or steps <= 0:
            raise ValueError("steps must be a positive integer.")
        if not math.isfinite(tau_max) or tau_max <= 0:
            raise ValueError("tau_max must be finite and > 0.")
        if not math.isfinite(m_phi) or m_phi <= 0:
            raise ValueError("m_phi must be finite and > 0.")
        if not math.isfinite(gamma_0) or gamma_0 < 0:
            raise ValueError("gamma_0 must be finite and >= 0.")

        self.steps = steps
        self.tau_max = tau_max
        self.dt = tau_max / steps
        self.m_phi = m_phi
        self.gamma_0 = gamma_0

    def rhs(
        self,
        tau: float,
        state: Tuple[float, float, float, float],
    ) -> Tuple[float, float, float, float]:
        v_k, v_dot, phi, phi_dot = state

        if not all(math.isfinite(x) for x in state):
            raise FloatingPointError("Non-finite state encountered.")
        if v_k <= 0.0:
            raise ValueError("Positive-volume domain violated: V_K <= 0.")

        i_1 = 1.0 + 0.2 * math.sin(2.0 * self.m_phi * tau)
        s_source = (i_1 ** 2) * math.cos(2.0 * self.m_phi * tau)

        zeta = 1.5 + 0.1 * v_k
        zeta_prime = 0.1
        v_eff_prime = 0.05 * v_k

        v_ddot = (
            -(zeta_prime / (2.0 * zeta)) * (v_dot ** 2)
            -(v_eff_prime / zeta)
            +(self.gamma_0 * phi * (v_dot ** 2)) / (zeta * v_k)
        )

        phi_ddot = (
            -(self.m_phi ** 2) * phi
            -(self.gamma_0 / v_k) * (v_dot ** 2)
            + 0.01 * s_source
        )

        return (v_dot, v_ddot, phi_dot, phi_ddot)

    @staticmethod
    def add_state(
        state: Tuple[float, ...],
        derivative: Tuple[float, ...],
        scale: float,
    ) -> Tuple[float, ...]:
        return tuple(x + scale * dx for x, dx in zip(state, derivative))

    def rk4_step(
        self,
        tau: float,
        state: Tuple[float, float, float, float],
    ) -> Tuple[float, float, float, float]:
        h = self.dt
        k1 = self.rhs(tau, state)
        k2 = self.rhs(tau + 0.5 * h, self.add_state(state, k1, 0.5 * h))
        k3 = self.rhs(tau + 0.5 * h, self.add_state(state, k2, 0.5 * h))
        k4 = self.rhs(tau + h, self.add_state(state, k3, h))

        return tuple(
            x + (h / 6.0) * (a + 2.0 * b + 2.0 * c + d)
            for x, a, b, c, d in zip(state, k1, k2, k3, k4)
        )

    def diagnostic_energy(
        self,
        state: Tuple[float, float, float, float],
    ) -> float:
        _, v_dot, phi, phi_dot = state
        return 0.5 * (v_dot ** 2 + phi_dot ** 2) + 0.5 * (self.m_phi ** 2) * (phi ** 2)

    def execute_trajectory(self) -> Dict[str, Any]:
        tau = 0.0
        state = (1.0, 0.0, 1.245, 0.0)
        initial_energy = self.diagnostic_energy(state)

        max_relative_energy_change = 0.0
        max_curvature_like_diagnostic = 0.0
        min_v_k = state[0]

        for step in range(self.steps):
            try:
                state = self.rk4_step(tau, state)
                tau += self.dt
                v_k, v_dot, phi, phi_dot = state

                if not all(math.isfinite(x) for x in state):
                    return {
                        "status": "INVALID",
                        "reason": "Non-finite trajectory state.",
                        "failure_step": step + 1,
                        "failure_tau": tau,
                        "state": state,
                    }

                if v_k <= 0.0:
                    return {
                        "status": "INVALID",
                        "reason": "Positive volume domain violated: V_K <= 0.",
                        "failure_step": step + 1,
                        "failure_tau": tau,
                        "v_k": v_k,
                        "state": state,
                    }

                min_v_k = min(min_v_k, v_k)
                current_energy = self.diagnostic_energy(state)
                relative_energy_change = abs(
                    (current_energy - initial_energy) / max(abs(initial_energy), 1.0e-12)
                )
                max_relative_energy_change = max(max_relative_energy_change, relative_energy_change)

                rhs = self.rhs(tau, state)
                curvature_like_diagnostic = abs(rhs[1] ** 2 + rhs[3] ** 2) / (v_k ** 2 + 1.0e-6)
                max_curvature_like_diagnostic = max(max_curvature_like_diagnostic, curvature_like_diagnostic)

            except (ValueError, FloatingPointError, OverflowError, ZeroDivisionError) as exc:
                return {
                    "status": "INVALID",
                    "reason": str(exc),
                    "failure_step": step + 1,
                    "failure_tau": tau,
                    "state": state,
                }

        return {
            "status": "COMPLETED",
            "tau_final": tau,
            "final_state": {"v_k": state[0], "v_dot": state[1], "phi": state[2], "phi_dot": state[3]},
            "min_v_k": min_v_k,
            "diagnostic_energy_initial": initial_energy,
            "diagnostic_energy_max_relative_change": max_relative_energy_change,
            "max_curvature_like_diagnostic": max_curvature_like_diagnostic,
            "grid_steps": self.steps,
            "dt": self.dt,
            "solver": "RK4",
            "energy_is_formally_conserved": False,
        }


# ==============================================================================
# 4. ATHENA AUDIT HARNESS
# ==============================================================================

class ATHENAAuditHarness:

    def __init__(self, test_id: str, parameters: Dict[str, Any]):
        self.record = ATHENARecord(
            test_id=test_id,
            framework_version="D-Vector-TOE-v35",
            run_timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters=parameters,
            environment=capture_runtime_fingerprint(),
        )

    def attach_source_code(self, source_code: str):
        self.record.source_code_hash = hashlib.sha256(source_code.encode("utf-8")).hexdigest()

    def run_audit(self):
        try:
            kernel = ModulusInvariantKernel(
                steps=int(self.record.parameters["grid_steps"]),
                tau_max=float(self.record.parameters["domain_tau_max"]),
                m_phi=float(self.record.parameters["scalar_mass_m_phi"]),
                gamma_0=float(self.record.parameters["gamma_0"]),
            )
            raw_output = kernel.execute_trajectory()
        except Exception as exc:
            raw_output = {"status": "INVALID", "reason": f"Kernel initialization failed: {exc}"}

        self.record.raw_numerical_output = raw_output
        self.record.execution_status = "EXECUTED"

        if raw_output.get("status") == "INVALID":
            self.record.athena_ledger_state = "INVALID"
            self.record.provenance_status = "EXECUTED_WITH_INVALID_TRAJECTORY"
            self.record.scientific_status = "NOT_ESTABLISHED"
        elif raw_output.get("status") == "COMPLETED":
            self.record.athena_ledger_state = "PASS"
            self.record.provenance_status = "VERIFIED_COMPUTATION"
            self.record.scientific_status = "NOT_ESTABLISHED"
        else:
            self.record.athena_ledger_state = "FAIL"
            self.record.provenance_status = "UNEXPECTED_EXECUTION_STATE"
            self.record.scientific_status = "NOT_ESTABLISHED"

        if self.record.athena_ledger_state not in VALID_LEDGER_STATES:
            raise RuntimeError("Invalid ATHENA ledger state.")

    def finalize(self) -> Dict[str, Any]:
        record_dict = asdict(self.record)
        record_dict["manifest_hash"] = None
        canonical_serialization = json.dumps(record_dict, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        self.record.manifest_hash = hashlib.sha256(canonical_serialization.encode("utf-8")).hexdigest()
        return asdict(self.record)


# ==============================================================================
# 5. EXECUTION ENTRY POINT
# ==============================================================================

if __name__ == "__main__":
    test_params = {
        "scalar_mass_m_phi": 1.2450,
        "gamma_0": 0.1,
        "grid_steps": 4096,
        "domain_tau_max": 100.0,
        "energy_conservation_threshold": 1.0e-12,
    }

    harness = ATHENAAuditHarness(test_id="A12-R3", parameters=test_params)

    try:
        with open(__file__, "r", encoding="utf-8") as source_file:
            harness.attach_source_code(source_file.read())
    except (NameError, OSError) as exc:
        harness.record.provenance_status = f"SOURCE_HASH_UNAVAILABLE: {exc}"

    harness.run_audit()
    final_manifest = harness.finalize()

    print("=" * 80)
    print("ATHENA AUDIT ENGINE — FINAL MANIFEST REPORT")
    print("=" * 80)
    print(json.dumps(final_manifest, indent=4, sort_keys=True))
    print("=" * 80)
    print(f"LEDGER STATE DETERMINATION : {final_manifest['athena_ledger_state']}")
    print(f"EXECUTION STATUS            : {final_manifest['execution_status']}")
    print(f"PROVENANCE STATUS           : {final_manifest['provenance_status']}")
    print(f"SCIENTIFIC STATUS            : {final_manifest['scientific_status']}")
    print(f"CRYPTOGRAPHIC MANIFEST HASH : {final_manifest['manifest_hash']}")
    print("=" * 80)
