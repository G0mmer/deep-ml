import torch

def diag(A: torch.Tensor) -> torch.Tensor:
    return torch.Tensor([A[i,i] for i in range(len(A))])
    
