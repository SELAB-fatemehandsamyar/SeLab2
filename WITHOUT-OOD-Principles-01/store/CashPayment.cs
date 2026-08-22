public class CashPayment : PaymentMethod {
    public void pay(double amount) {
        System.out.println("Paid $" + amount + " with Cash");
    }
}