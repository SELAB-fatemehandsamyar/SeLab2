public class Order {
    private double amount;
    private String status;

    public Order(double amount) {
        this.amount = amount;
        this.status = "pending";
    }

    public void payWithCreditCard(double amount) {
        System.out.println("Processing credit card payment for $" + amount);
        this.amount = 0;
        status = "paid";
    }

    public void payWithCash(double amount) {
        System.out.println("Processing cash payment for $" + amount);
        if (amount <= 100) {
            System.out.println("Cash payment accepted");
            this.amount = 0;
            status = "paid";
        } else {
            System.out.println("Cash payment too large");
        }
    }

    public void checkout() {
        System.out.println("Checkout initiated for $" + amount);
    }
}

public class Main {
    public static void main(String[] args) {
        Order order = new Order(50.0);
        order.payWithCreditCard(50.0);
        order.payWithCash(30.0);
        order.checkout();
    }
}