# region imports
import torch
import torch.nn as nn
# endregion


# region HelloModule
class HelloModule(nn.Module):
    """
    A minimal custom module that prints 'hello world' when called.
    """

    def __init__(self):
        """
        Initialize the module.
        """
        # ! mandatory: initializes nn.Module internals
        super().__init__()  
        
        # print simple test message
        print("Module initialized!")  

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Define the forward computation of the module.

        Args:
            x (torch.Tensor): Input tensor.

        Returns:
            torch.Tensor: Output tensor (same as input in this example).

        Notes:
            In PyTorch, when you call the instance like `m(x)`,
            it automatically invokes this method:
                m(x)  -->  m.forward(x)
        """
        print("hello world")

        # PyTorch expects this to return a tensor
        return x
# endregion

# region main
def main():
    # Step 1: instantiate the module (runs __init__)
    m = HelloModule()

    # Step 2: create a dummy tensor to feed into the module
    dummy = torch.tensor([1.0])

    # Step 3: call the module like a function
    out = m(dummy)

    # Step 4: print the returned tensor (should be same as input)
    print("output tensor:", out)
# endregion


# region entry point
if __name__ == "__main__":
    main()
# endregion
