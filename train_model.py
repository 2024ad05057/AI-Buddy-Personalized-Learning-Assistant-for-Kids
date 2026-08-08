import os
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

# -----------------------------
# Configuration
# -----------------------------

BATCH_SIZE = 64
EPOCHS = 3
LEARNING_RATE = 0.001

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# -----------------------------
# Dataset
# -----------------------------

transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.1307,), (0.3081,))
])

train_dataset = datasets.MNIST(
    root="dataset",
    train=True,
    download=True,
    transform=transform
)

test_dataset = datasets.MNIST(
    root="dataset",
    train=False,
    download=True,
    transform=transform
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)

# -----------------------------
# CNN Model
# -----------------------------

class DigitCNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(

            nn.Conv2d(1,32,3,padding=1),
            nn.ReLU(),

            nn.MaxPool2d(2),

            nn.Conv2d(32,64,3,padding=1),
            nn.ReLU(),

            nn.MaxPool2d(2),

            nn.Flatten(),

            nn.Linear(64*7*7,128),
            nn.ReLU(),

            nn.Linear(128,10)

        )

    def forward(self,x):
        return self.network(x)

# -----------------------------
# Training
# -----------------------------

model = DigitCNN().to(DEVICE)

criterion = nn.CrossEntropyLoss()

optimizer = optim.Adam(
    model.parameters(),
    lr=LEARNING_RATE
)

print("Training Started...\n")

for epoch in range(EPOCHS):

    model.train()

    running_loss = 0

    for images,labels in train_loader:

        images = images.to(DEVICE)
        labels = labels.to(DEVICE)

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(outputs,labels)

        loss.backward()

        optimizer.step()

        running_loss += loss.item()

    print(
        f"Epoch {epoch+1}/{EPOCHS} Loss : {running_loss:.4f}"
    )

print("\nTraining Completed!")

# -----------------------------
# Testing
# -----------------------------

model.eval()

correct = 0
total = 0

with torch.no_grad():

    for images,labels in test_loader:

        images = images.to(DEVICE)
        labels = labels.to(DEVICE)

        outputs = model(images)

        _,predicted = torch.max(outputs.data,1)

        total += labels.size(0)

        correct += (predicted==labels).sum().item()

accuracy = 100*correct/total

print(f"\nAccuracy : {accuracy:.2f}%")

# -----------------------------
# Save Model
# -----------------------------

os.makedirs("models",exist_ok=True)

torch.save(
    model.state_dict(),
    "models/best_model.pth"
)

print("\nModel Saved Successfully!")