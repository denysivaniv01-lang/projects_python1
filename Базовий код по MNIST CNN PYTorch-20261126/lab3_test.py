import matplotlib.pyplot as plt
from PIL import Image
import torch
import torchvision.transforms as transforms

from lab2_train import SimpleNet

model = SimpleNet()
model.load_state_dict(torch.load("mnist_model.pth", weights_only=True))
model.eval()

transform = transforms.Compose([
    transforms.Resize((28, 28)),
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,)),
])


def predict(image_path):
    img = Image.open(image_path).convert("L")
    img_tensor = transform(img).unsqueeze(0)

    with torch.no_grad():
        outputs = model(img_tensor)
        _, pred = torch.max(outputs, 1)
        digit = pred.item()

    print(f"Передбачена цифра: {digit}")

    plt.imshow(img, cmap="gray")
    plt.title(f"Прогноз: {digit}")
    plt.show()


if __name__ == "__main__":
    predict("my_digit0.png")
    predict("my_digit1.png")
    predict("my_digit9.png")
