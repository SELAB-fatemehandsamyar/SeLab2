public class Main {
    public static void main(String[] args) {
        Order order = new Order(100.0);
        
        // Using credit card (existing)
        order.setPaymentMethod(new CreditCardPayment());
        order.checkout();
        
        // Using cash (new feature)
        order.setPaymentMethod(new CashPayment());
        order.checkout();
    }
}