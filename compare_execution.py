"""
compare_execution.py

Fills in the `compare_execution()` stub from the FUSO (Fundamentos de Sistemas
Operativos) deployment project — Segundo ejercicio / apartado2 of the base
Flask app cloned from ProyectoFUSO. Benchmarks sequential vs. parallel
(2-process) matrix multiplication.

Adapted from the equivalent exercise already solved in Practica 5
(Apartado2_multiplicacion_matrices_Alejandro.py) to match this project's
required function signature.
"""

import time
import multiprocessing
from typing import Tuple

import numpy as np


def multiplica_matrices(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Naive triple-loop matrix multiplication (no numpy shortcuts)."""
    C = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                C[i][j] += A[i][k] * B[k][j]
    return C


def genera_matriz_aleatoria(filas: int, columnas: int) -> np.ndarray:
    return np.random.random((filas, columnas))


def _multiplica_tamano(tam: int) -> None:
    """Worker used by the parallel branch: builds and multiplies one tam x tam pair."""
    A = genera_matriz_aleatoria(tam, tam)
    B = genera_matriz_aleatoria(tam, tam)
    multiplica_matrices(A, B)


def compare_execution() -> Tuple[float, float]:
    """
    Compare execution time of sequential vs parallel processing for training models on a synthetic dataset.

    Returns:
        Tuple[float, float]: A tuple containing the execution times for sequential and parallel processing.
    """
    sequential_time = 0
    parallel_time = 0
    matrix_sizes = [310, 210, 400, 160]

    ##CODE FOR STUDENTS
    # Sequential: multiply each pair one after another
    start_seq = time.perf_counter()
    for size in matrix_sizes:
        A = genera_matriz_aleatoria(size, size)
        B = genera_matriz_aleatoria(size, size)
        multiplica_matrices(A, B)
    sequential_time = time.perf_counter() - start_seq

    # Parallel: 2 worker processes. Largest matrices are dispatched first so
    # no single expensive job is left running alone at the end (better load
    # balance across the 2 workers).
    start_par = time.perf_counter()
    sizes_by_decreasing_cost = sorted(matrix_sizes, reverse=True)
    with multiprocessing.Pool(2) as pool:
        pool.map(_multiplica_tamano, sizes_by_decreasing_cost)
    parallel_time = time.perf_counter() - start_par
    # END CODE FOR STUDENTS

    return sequential_time, parallel_time


if __name__ == "__main__":
    seq, par = compare_execution()
    speed_up = seq / par if par else float("inf")
    print(f"tiempo secuencial: {seq:.4f}s, tiempo paralelo (2 procesos): {par:.4f}s")
    print(f"speed up: {speed_up:.2f}x")
