package sorting;

public class MergeSort {

    public static void merge(int[] arr, int start, int mid, int end) {

        int n1 = mid - start + 1;
        int n2 = end - mid;

        int[] left = new int[n1];
        int[] right = new int[n2];

        for (int i = 0; i < n1; i++)
            left[i] = arr[start + i];
        for (int i = 0; i < n2; i++)
            right[i] = arr[mid + i + 1];

        // merge both the array
        int k = start;
        int i = 0, j = 0;
        while (i < n1 && j < n2) {
            if (left[i] < right[j]) {
                arr[k++] = left[i++];
            } else {
                arr[k++] = right[j++];
            }
        }

        // for the array left
        while (i < n1)
            arr[k++] = left[i++];

        // for the array right
        while (j < n2)
            arr[k++] = right[j++];
    }

    public static void merge_sort(int[] arr, int start, int end) {
        if (start >= end)
            return;

        int mid = start + (end - start) / 2;

        // left merge sort
        merge_sort(arr, start, mid);

        // right merge sort
        merge_sort(arr, mid + 1, end);

        merge(arr, start, mid, end);
    }

    public static void main(String[] args) {
        int[] arr = new int[] { 3, 4, 1, 2, 9, 0, 10 };

        // sort the array
        merge_sort(arr, 0, arr.length - 1);

        for (int elem : arr)
            System.out.print(elem + "\t");

        System.out.println();
    }
}