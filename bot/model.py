import torch

def save_model(model, path="models/model.pt"):
    torch.save(model.state_dict(), path)

def load_model(model, path="models/model.pt"):
    model.load_state_dict(torch.load(path))
    return model