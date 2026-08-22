public interface PaymentMethod {
    void pay(double amount);
}

public class PaymentProcessor {
    private PaymentMethod paymentMethod;
    private double balance;

    public PaymentProcessor(double initialBalance) {
        this.balance = initialBalance;
    }

    public void setPaymentMethod(PaymentMethod paymentMethod) {
        this.paymentMethod = paymentMethod;
    }

    public void processPayment(double amount) {
        if (paymentMethod == null) {
            System.out.println("Error: No payment method selected");
            return;
        }
        if (amount > balance) {
            System.out.println("Error: Insufficient balance");
            return;
        }
        paymentMethod.pay(amount);
        balance -= amount;
        System.out.println("Remaining balance: $" + balance);
    }
}

public class Order {
    private double amount;
    private String status;

    public Order(double amount) {
        this.amount = amount;
        this.status = "pending";
    }

    public void payWithCreditCard(double amount) {
        // Hardcoded credit card logic - not flexible
        System.out.println("Processing credit card payment for $" + amount);
        this.amount = 0;
        status = "paid";
    }

    public void payWithCash(double amount) {
        // Different implementation - duplicated logic
        System.out.println("Processing cash payment for $" + amount);
        if (amount <= 100) {  // Arbitrary limit
            System.out.println("Cash payment accepted");
            this.amount = 0;
            status = "paid";
        } else {
            System.out.println("Cash payment too large");
        }
    }

    public void checkout() {
        // Client must remember to call specific payment method
        System.out.println("Checkout initiated for $" + amount);
    }
}

public class Main {
    public static void main(String[] args) {
        Order order = new Order(50.0);
        
        // Client code must know which payment method to use
        order.payWithCreditCard(50.0);
        
        // Later, if cash is needed, different method is called
        order.payWithCash(30.0);
        
        order.checkout();
    }
}