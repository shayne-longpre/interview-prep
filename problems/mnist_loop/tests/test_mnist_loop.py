import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision.datasets import FakeData
from torchvision import transforms

from problems.mnist_loop import starter


def make_fake_loaders(batch_size: int = 16):
    transform = transforms.ToTensor()
    train_ds = FakeData(size=64, image_size=(1, 28, 28), num_classes=10, transform=transform)
    test_ds = FakeData(size=32, image_size=(1, 28, 28), num_classes=10, transform=transform)
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    test_loader = DataLoader(test_ds, batch_size=batch_size)
    return train_loader, test_loader


def test_train_one_epoch_runs():
    device = torch.device("cpu")
    model = starter.SmallCNN().to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    train_loader, _ = make_fake_loaders()

    loss = starter.train_one_epoch(model, train_loader, criterion, optimizer, device)
    assert isinstance(loss, float)
    assert loss > 0


def test_evaluate_reports_loss_and_acc():
    device = torch.device("cpu")
    model = starter.SmallCNN().to(device)
    criterion = nn.CrossEntropyLoss()
    _, test_loader = make_fake_loaders()

    loss, acc = starter.evaluate(model, test_loader, criterion, device)
    assert isinstance(loss, float)
    assert 0 <= acc <= 1


def test_train_mnist_end_to_end():
    train_loader, test_loader = make_fake_loaders(batch_size=8)
    result = starter.train_mnist(epochs=2, batch_size=8, lr=0.1, train_loader=train_loader, test_loader=test_loader)
    assert isinstance(result, starter.TrainResult)
    assert result.train_loss > 0 and result.test_loss > 0
    assert 0 <= result.test_acc <= 1
