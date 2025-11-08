# region imports
import torch
import torch.nn as nn
# endregion


# region LinearHello
class LinearHello(nn.Module):
    """A simple module that contains one linear layer."""

    def __init__(self):
        """
        Initialize the module.
        """
        super().__init__()

        # * This fully connected layer automatically initializes 
        # * weights and biases.automattically
        # ? fully connected: every output neuron sees all input neurons
        # `in_features=1`, `out_features=1`
        self.fc = nn.Linear(1, 1)
        
        print("LinearHello initialized with one weight and one bias")

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """The forward pass applies the linear layer to the input tensor.

        Args:
            x (torch.Tensor): Input tensor of shape [batch_size, in_features].

        Returns:
            torch.Tensor: Output tensor of shape [batch_size, out_features].
        """
        
        print("input:", x)
        y = self.fc(x)
        print("output:", y)
        return y
# endregion


# region main
def main():
    """
    Main function to demonstrate the LinearHello model.
    """
    # Step 1: Instantiate the model
    model = LinearHello()

    # Step 2: Create a dummy input tensor
    # This 2D list creates a tesnor with batch size of 1, and 1 feature
    x = torch.tensor([[2.0]])

    # Step 3: Pass the input through the model
    out = model(x)

    # Step 4: Print the model's parameters
    # Note that `.parameters()` is a generator.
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