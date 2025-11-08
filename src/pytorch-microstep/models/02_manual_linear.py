"""A module that implements a linear layer manually.

This file is the *third microstep* in our PyTorch journey.
We demonstrate how a linear layer can be constructed from scratch
using `nn.Parameter` to manually define the weights and biases.
This reveals the "magic" behind `nn.Linear`.

Learning objectives:
    1. Understand that `nn.Linear` is just a convenience wrapper.
    2. Learn how to define custom trainable parameters with `nn.Parameter`.
    3. See how the forward pass `y = Wx + b` is implemented with tensor operations.
    4. Compare this manual implementation with the built-in `nn.Linear`.
"""

# region imports
import torch
import torch.nn as nn
# endregion


# region ManualLinear
class ManualLinear(nn.Module):
    """A module that manually implements a single linear layer.

    This class replicates the functionality of `nn.Linear(1, 1)`
    by defining its own `weight` and `bias` parameters using
    `nn.Parameter`.
    """

    def __init__(self):
        """Initialize the manual linear layer.

        We create two `nn.Parameter` objects:
        - `self.weight`: A tensor of shape [out_features, in_features].
        - `self.bias`: A tensor of shape [out_features].

        Wrapping a tensor in `nn.Parameter` tells PyTorch that it is a
        trainable model parameter.
        """
        super().__init__()
        # `out_features=1`, `in_features=1`
        self.weight = nn.Parameter(torch.randn(1, 1))
        self.bias = nn.Parameter(torch.randn(1))

        print("ManualLinear initialized with:")
        print(f"  weight = {self.weight.data}")
        print(f"  bias   = {self.bias.data}")

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Perform the forward pass using manual tensor operations.

        This implements the equation: y = x @ W.T + b

        Args:
            x (torch.Tensor): Input tensor of shape [batch_size, in_features].

        Returns:
            torch.Tensor: Output tensor of shape [batch_size, out_features].
        """
        print("input:", x)

        # Matrix multiplication: (N, 1) @ (1, 1) -> (N, 1)
        y = x @ self.weight.T + self.bias
        
        print("output:", y)
        
        return y
# endregion

# region main
def main():
    """Main function to demonstrate the ManualLinear module."""
    # Step 1: Instantiate the model
    model = ManualLinear()

    # Step 2: Create a dummy input tensor
    # linear layer expects shape of [batch_size, in_features] (i.e., 2D tensor)
    # Here, batch_size=1 and in_features=1
    x = torch.tensor([[2.0]])

    # Step 3: Pass the input through the model
    out = model(x)

    # Step 4: Print the model's parameters
    print("\nModel parameters:")
    for name, param in model.named_parameters():
        if param.requires_grad:
            print(name, param.data)
    
    output_value = out.item()
    print(f"\nFinal output value: {output_value}") 
# endregion


# region entry point
if __name__ == "__main__":
    main()
# endregion