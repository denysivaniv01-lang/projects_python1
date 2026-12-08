import time
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms

from lab1_data import train_dataset, test_dataset


class SimpleNet(nn.Module):
    def __init__(self):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(784, 256)
        self.fc2 = nn.Linear(256, 128)
        self.fc3 = nn.Linear(128, 64)
        self.fc4 = nn.Linear(64, 10)

    def forward(self, x):
        x = x.view(-1, 784)
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = F.relu(self.fc3(x))
        x = self.fc4(x)
        return x


if __name__ == "__main__":
    batch_size = 64
    train_loader = torch.utils.data.DataLoader(
        train_dataset, batch_size=batch_size, shuffle=True
    )
    test_loader = torch.utils.data.DataLoader(
        test_dataset, batch_size=batch_size, shuffle=False
    )
    model = SimpleNet()
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    while True:
        try:
            N = int(input("Введіть кількість епох (N): "))
            if N > 0:
                break
            print("Кількість епох має бути більшою за 0.")
        except Exception:
            print("Будь ласка, введіть тільки ціле число.")

    print(f"Кількість епох: {N}")
    num_epochs = N

    start_time = time.time()

    for epoch in range(num_epochs):
        print(f"Епоха {epoch + 1}/{num_epochs}")
        model.train()
        correct = 0
        total = 0

        for images, labels in train_loader:
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

        accuracy = 100 * correct / total
        print(f"Точність процесу навчання: {accuracy:.2f}%")

    waste_time = time.time() - start_time
    print(f"Час навчання: {waste_time:.2f} сек")

    test_correct = 0
    test_total = 0
    model.eval()

    with torch.no_grad():
        for images, labels in test_loader:
            outputs = model(images)
            _, predicted = torch.max(outputs.data, 1)
            test_total += labels.size(0)
            test_correct += (predicted == labels).sum().item()

    test_accuracy = 100 * test_correct / test_total
    print(f"Точність моделі: {test_accuracy:.2f}%")

    torch.save(model.state_dict(), "mnist_model.pth")
