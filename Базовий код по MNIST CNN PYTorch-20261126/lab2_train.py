
import time
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms

class SimpleNet(nn.Module):
    def __init__(self):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(784, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, 10)

    def forward(self, x):
        x = x.view(-1, 784)
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = self.fc3(x)
        return x


if __name__ == "__main__":
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,))
    ])
train_dataset = torchvision.datasets.MNIST(
    root='./data',
    train=True,
    download=True,
    transform=transform
)


test_dataset = torchvision.datasets.MNIST(
    root='./data',
    train=False,
    download=True,
    transform=transform
)
batch_size = 64


train_loader = torch.utils.data.DataLoader(
    train_dataset,
    batch_size=batch_size,
    shuffle=True
)


test_loader = torch.utils.data.DataLoader(
    test_dataset,
    batch_size=batch_size,
    shuffle=True
)


class SimpleNet(nn.Module):
    def __init__(self):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(784, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, 10)

    def forward(self, x):
        x = x.view(-1, 784)
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = self.fc3(x)

        return x


# Створюємо екземпляр (об'єкт)  моделі
model = SimpleNet()

criterion = nn.CrossEntropyLoss()


optimizer = optim.Adam(model.parameters(), lr=0.001)


num_epochs = 5


for epoch in range(num_epochs):
    start_time = time.time()
    print(f"Епоха {epoch + 1}/{num_epochs}")

    model.train()

    correct = 0
    total = 0

    for batch_idx, (images, labels) in enumerate(train_loader):
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()
# Зробити так щоб виводилося на скільки відсотків модель навчилась , та скільки навчання зайняло часу
accuracy = 100 * correct / total
print(f"Точність процесу навчання: {accuracy:.2f}%")
waste_time = time.time() - start_time
print(f"Час навчання: {waste_time:.2f} сек")
# тут треба реалізувати подбіну логіку для тестових даних , за приклад візьміть логіку для навчання (код вище)
test_correct = 0
test_total = 0
model.eval()


with torch.no_grad():
    for images, labels in test_loader:
        outputs = model(images)
        total_loss = criterion(outputs, labels)
        _, predicted = torch.max(outputs.data, 1)
        test_total += labels.size(0)
        test_correct += (predicted == labels).sum().item()

# Вивести точність моделі на тестових даних у відсотках
test_accuracy = 100 * test_correct / test_total
print(f"Точність моделі: {test_accuracy:.2f}%")
# Зберегти модель у файл 'mnist_model.pth'
if __name__ == "__main__":
  torch.save(model.state_dict(), "mnist_model.pth")
