import matplotlib.pyplot as plt
from PIL import Image, ImageOps
import torch
import torch.nn.functional as F
import torchvision.transforms as transforms

from lab2_train import SimpleNet

model = SimpleNet()
model.load_state_dict(torch.load("mnist_model.pth", weights_only=True))
model.eval()


def load_image(image_path):
  img = Image.open(image_path)
  img = img.convert("L")
  img = img.resize((28, 28), Image.Resampling.LANCZOS)
  img = ImageOps.invert(img)

  transform = transforms.Compose([
      transforms.ToTensor(),
      transforms.Normalize((0.5,), (0.5,)),
  ])
  img_tensor = transform(img)
  img_tensor = img_tensor.unsqueeze(0)
  return img_tensor, img


def predict(image_path):
  img_tensor, img = load_image(image_path)

  with torch.no_grad():
    outputs = model(img_tensor)
    probs = F.softmax(outputs, dim=1).squeeze(0)
    pred = torch.argmax(probs).item()

  print(f"Передбачена цифра: {pred}")

  fig, ax = plt.subplots(1, 2, figsize=(8, 3.5))
  ax[0].imshow(img, cmap="gray")
  ax[0].set_title("Зображення")

  ax[1].bar(range(10), (probs * 100).tolist())
  ax[1].set_xticks(range(10))
  ax[1].set_title(f"Прогноз: {pred}")

  plt.tight_layout()
  plt.show()


if __name__ == "__main__":
  predict("my_digit0.png")
  predict("my_digit1.png")
  predict("my_digit2.png")
  predict("my_digit3.png")
  predict("my_digit4.png")
  predict("my_digit5.png")
  predict("my_digit6.png")
  predict("my_digit7.png")
  predict("my_digit8.png")
  predict("my_digit9.png")
