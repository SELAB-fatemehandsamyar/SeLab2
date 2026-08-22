public class CreditCardPayment : PaymentMethod {
    public void pay(double amount) {
        System.out.println("Paid $" + amount + " with Credit Card");
    }
}