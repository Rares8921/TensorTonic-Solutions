import torch

def neuron_backward(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor, upstream_gradient: torch.Tensor) -> tuple:
    """
    Returns a tuple of tensors: output, input gradients, weight gradients, bias gradient.
    """
    a = torch.dot(inputs, weights) + bias
    y = torch.tanh(a)

    grad = upstream_gradient * (1 - y.square())

    grad_inputs = grad * weights
    grad_weights = grad * inputs
    grad_bias = grad

    return (y, grad_inputs, grad_weights, grad_bias)