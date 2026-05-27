import numpy as np
from src.circuits.quantum_circuit import QuantumCircuit

def basic_circuit_example():
    """Create and run a basic quantum circuit (Bell state)"""
    print("Creating a 2-qubit quantum circuit...")
    qc = QuantumCircuit(2)
    
    # Create Bell state: |Φ+> = (|00> + |11>)/√2
    qc.h(0)      # Hadamard on qubit 0
    qc.cx(0, 1)  # CNOT with qubit 0 as control, qubit 1 as target
    
    # Measure the circuit
    print("Measuring the circuit...")
    counts = qc.measure(shots=1024)
    
    print(f"Measurement results: {counts}")
    print("Expected: approximately 500 |00> and 500 |11> (Bell state)")
    
    return counts

def superposition_example():
    """Create a superposition state"""
    print("\nCreating superposition on single qubit...")
    qc = QuantumCircuit(1)
    qc.h(0)  # Put qubit in |+> state
    
    counts = qc.measure(shots=1024)
    print(f"Measurement results: {counts}")
    print("Expected: approximately 500 |0> and 500 |1> (equal superposition)")
    
    return counts

def interference_example():
    """Demonstrate quantum interference"""
    print("\nCreating quantum interference...")
    qc = QuantumCircuit(2)
    qc.h(0)      # First qubit in superposition
    qc.h(1)      # Second qubit in superposition
    qc.cx(0, 1)  # Entangle them
    qc.h(0)      # Apply Hadamard again to first qubit
    qc.h(1)      # Apply Hadamard again to second qubit
    
    counts = qc.measure(shots=1024)
    print(f"Measurement results: {counts}")
    print("Expected: predominantly |00> due to quantum interference")
    
    return counts

if __name__ == "__main__":
    print("Quantum Machine Learning Framework - Examples")
    print("=" * 50)
    
    # Run examples
    basic_circuit_example()
    superposition_example()
    interference_example()
    
    print("\nExamples completed successfully!")