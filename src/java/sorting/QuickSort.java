package sorting;

public class QuickSort {

    private static int partition(int[] arr, int start, int end) {
        int pivot = arr[end];

        int i = start - 1;

        for (int j = start; j <= end; j++) {
            if (arr[j] < pivot) {
                i++;
                swap(arr, i, j);
            }
        }

        swap(arr, i + 1, end);
        return i + 1;
    }

    public static void quick_sort(int[] arr, int start, int end) {
        // base
        if (start >= end)
            return;

        int pivotIdx = partition(arr, start, end);

        quick_sort(arr, start, pivotIdx - 1);
        quick_sort(arr, pivotIdx + 1, end);
    }

    public static void swap(int[] arr, int i, int j) {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }

    public static void main(String[] args) {
        int[] arr = new int[] { 3, 4, 1, 2, 9, 0, 10 };

        // sort the array
        quick_sort(arr, 0, arr.length - 1);

        for (int elem : arr)
            System.out.print(elem + "\t");

        System.out.println();
    }

}
