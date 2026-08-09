import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import time
from modules.llmops import log_usage


# ----------------------------
# CNN Model
# ----------------------------

class DigitCNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(

            nn.Conv2d(1, 32, 3, padding=1),
            nn.ReLU(),

            nn.MaxPool2d(2),

            nn.Conv2d(32, 64, 3, padding=1),
            nn.ReLU(),

            nn.MaxPool2d(2),

            nn.Flatten(),

            nn.Linear(64 * 7 * 7, 128),
            nn.ReLU(),

            nn.Linear(128, 10)
        )

    def forward(self, x):
        return self.network(x)


DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


model = DigitCNN()

model.load_state_dict(
    torch.load(
        "models/best_model.pth",
        map_location=DEVICE
    )
)

model.to(DEVICE)
model.eval()


transform = transforms.Compose([

    transforms.Grayscale(),

    transforms.Resize((28, 28)),

    transforms.ToTensor(),

    transforms.Normalize(
        (0.1307,),
        (0.3081,)
    )
])


# ----------------------------
# Digit Prediction
# ----------------------------

def predict_digit(image_path):

    start = time.time()

    try:

        image = Image.open(image_path)

        image = transform(image)

        image = image.unsqueeze(0)

        image = image.to(DEVICE)

        with torch.no_grad():

            output = model(image)

            prediction = output.argmax(dim=1).item()

        end = time.time()

        log_usage(
            feature="Digit Recognition",
            prompt=image_path,
            response_time=end - start,
            status="Success"
        )

        return prediction

    except Exception as e:

        end = time.time()

        log_usage(
            feature="Digit Recognition",
            prompt=image_path,
            response_time=end - start,
            status="Failed"
        )

        raise e