public class Order {
    private double amount;
    private PaymentMethod paymentMethod;

    public Order(double amount) {
        this.amount = amount;
    }

    public void setPaymentMethod(PaymentMethod paymentMethod) {
        this.paymentMethod = paymentMethod;
    }

    public void checkout() {
        if (paymentMethod != null) {
            paymentMethod.pay(amount);
        } else {
            System.out.println("No payment method selected");
        }
    }
}