import numpy as np
import logging

logger = logging.getLogger(__name__)

class QuantumCircuit:
    def __init__(self, num_qubits):
        self.num_qubits = num_qubits
        self.state = np.zeros(2**num_qubits, dtype=complex)
        self.state[0] = 1.0  # Start in |0...0> state
        self.gates = []
    
    def h(self, qubit):
        """Apply Hadamard gate"""
        self.gates.append(('H', qubit))
        H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        self._apply_single_qubit_gate(qubit, H)
        logger.info(f"Applied H gate to qubit {qubit}")
    
    def x(self, qubit):
        """Apply Pauli-X (NOT) gate"""
        self.gates.append(('X', qubit))
        X = np.array([[0, 1], [1, 0]])
        self._apply_single_qubit_gate(qubit, X)
        logger.info(f"Applied X gate to qubit {qubit}")
    
    def y(self, qubit):
        """Apply Pauli-Y gate"""
        self.gates.append(('Y', qubit))
        Y = np.array([[0, -1j], [1j, 0]])
        self._apply_single_qubit_gate(qubit, Y)
        logger.info(f"Applied Y gate to qubit {qubit}")
    
    def z(self, qubit):
        """Apply Pauli-Z gate"""
        self.gates.append(('Z', qubit))
        Z = np.array([[1, 0], [0, -1]])
        self._apply_single_qubit_gate(qubit, Z)
        logger.info(f"Applied Z gate to qubit {qubit}")
    
    def rx(self, qubit, theta):
        """Apply RX rotation"""
        self.gates.append(('RX', qubit, theta))
        cos_half = np.cos(theta / 2)
        sin_half = np.sin(theta / 2)
        RX = np.array([[cos_half, -1j * sin_half], [-1j * sin_half, cos_half]])
        self._apply_single_qubit_gate(qubit, RX)
        logger.info(f"Applied RX({theta:.4f}) gate to qubit {qubit}")
    
    def ry(self, qubit, theta):
        """Apply RY rotation"""
        self.gates.append(('RY', qubit, theta))
        cos_half = np.cos(theta / 2)
        sin_half = np.sin(theta / 2)
        RY = np.array([[cos_half, -sin_half], [sin_half, cos_half]])
        self._apply_single_qubit_gate(qubit, RY)
        logger.info(f"Applied RY({theta:.4f}) gate to qubit {qubit}")
    
    def rz(self, qubit, theta):
        """Apply RZ rotation"""
        self.gates.append(('RZ', qubit, theta))
        exp_neg = np.exp(-1j * theta / 2)
        exp_pos = np.exp(1j * theta / 2)
        RZ = np.array([[exp_neg, 0], [0, exp_pos]])
        self._apply_single_qubit_gate(qubit, RZ)
        logger.info(f"Applied RZ({theta:.4f}) gate to qubit {qubit}")
    
    def cx(self, control, target):
        """Apply CNOT (controlled-NOT) gate"""
        self.gates.append(('CX', control, target))
        num_states = 2**self.num_qubits
        new_state = np.zeros(num_states, dtype=complex)
        
        for i in range(num_states):
            if (i >> control) & 1:
                flipped = i ^ (1 << target)
                new_state[flipped] = self.state[i]
            else:
                new_state[i] = self.state[i]
        
        self.state = new_state
        logger.info(f"Applied CX gate: control={control}, target={target}")
    
    def cz(self, control, target):
        """Apply CZ (controlled-Z) gate"""
        self.gates.append(('CZ', control, target))
        for i in range(len(self.state)):
            if ((i >> control) & 1) and ((i >> target) & 1):
                self.state[i] *= -1
        logger.info(f"Applied CZ gate: control={control}, target={target}")
    
    def measure(self, shots=1024):
        """Measure the circuit and return measurement counts"""
        probs = np.abs(self.state)**2
        num_states = len(probs)
        states = list(range(num_states))
        measurements = np.random.choice(states, size=shots, p=probs)
        
        counts = {}
        for m in measurements:
            bin_state = format(m, f'0{self.num_qubits}b')
            counts[bin_state] = counts.get(bin_state, 0) + 1
        
        logger.info(f"Measurement completed: {shots} shots")
        return counts
    
    def simulate(self):
        """Return the final statevector"""
        logger.info("Circuit simulation completed")
        return {"statevector": self.state, "gates": self.gates}
    
    def _apply_single_qubit_gate(self, qubit, gate):
        """Apply a single-qubit gate to the statevector"""
        num_states = 2**self.num_qubits
        new_state = np.zeros(num_states, dtype=complex)
        
        for i in range(num_states):
            bit_value = (i >> qubit) & 1
            other_bits = i & ~(1 << qubit)
            
            if bit_value == 0:
                new_state[i] += gate[0, 0] * self.state[i]
                new_state[i] += gate[0, 1] * self.state[i | (1 << qubit)]
            else:
                new_state[i] += gate[1, 0] * self.state[i & ~(1 << qubit)]
                new_state[i] += gate[1, 1] * self.state[i]
        
        self.state = new_state