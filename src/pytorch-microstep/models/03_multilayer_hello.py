import torch
import torch.nn as nn

class MultiLayerHello(nn.Module):
    """
    A simple multi-layer neural network module.
    """
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(1, 4),  # in_features=1 → hidden=4
            nn.ReLU(),        # non-linearity
            nn.Linear(4, 1),  # hidden=4 → out_features=1
        )
        print("Multi-layer model initialized!")

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        print("input:", x, "shape:", tuple(x.shape))
        y = self.net(x)
        print("output:", y, "shape:", tuple(y.shape))
        return y


def main():
    """
    Main function to demonstrate the MultiLayerHello model.
    """
    model = MultiLayerHello()
    x = torch.tensor([[2.0]])
    out = model(x)
    print("\nModel parameters:")
    for name, param in model.named_parameters():
        if param.requires_grad:
            print(name, param.data)

if __name__ == "__main__":
    main()
