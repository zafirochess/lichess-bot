import torch
import torch.nn as nn
import torch.optim as optim
import random


class SimpleModel(nn.Module):
    def __init__(self):
        super().__init__()

        self.net = nn.Sequential(
            nn.Linear(773, 256),
            nn.ReLU(),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Linear(128, 1)
        )

    def forward(self, x):
        return self.net(x)


def train():
    model = SimpleModel()

    optimizer = optim.Adam(model.parameters(), lr=0.001)

    criterion = nn.MSELoss()

    for epoch in range(100):

        x = torch.randn(32, 773)

        y = torch.randn(32, 1)

        pred = model(x)

        loss = criterion(pred, y)

        optimizer.zero_grad()

        loss.backward()

        optimizer.step()

        print(f"Epoch {epoch} Loss {loss.item()}")

    torch.save(model.state_dict(), "models/model.pt")


if __name__ == "__main__":
    train()