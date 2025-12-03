public class SquarePattern {

    // Function to print a square
    public static void printSquare(int size) {

        // Outer loop (rows)
        for (int i = 0; i < size; i++) {

            // Inner loop (columns)
            for (int j = 0; j < size; j++) {
                System.out.print("* ");
            }

            System.out.println(); // Move to next line
        }
    }

    public static void main(String[] args) {
        printSquare(5); // Call function with size 5
    }
}
