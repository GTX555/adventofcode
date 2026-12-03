package org.example;

import java.io.File;                  // Import the File class
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Scanner;             // Import the Scanner class to read text files
import java.util.function.Function;
import java.util.stream.Collectors;

public class Main {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>();

        try {
            File myObj = new File("input.txt");
            Scanner myReader = new Scanner(myObj);
            while (myReader.hasNextLine()) {
                list.add(Integer.parseInt(myReader.nextLine()));
            }

        } catch (Exception e) {
            System.out.println("An error occurred.");
            e.printStackTrace();
        }

        List<Integer> top3 = list.stream()
                .collect(Collectors.groupingBy(Function.identity(), Collectors.counting()))
                .entrySet().stream()
                .sorted(Map.Entry.<Integer, Long>comparingByValue().reversed())
                .limit(3)
                .map(Map.Entry::getKey)
                .collect(Collectors.toList());

        int ergebnis = 1;

        for (int i :  top3) {
            ergebnis *= i;
        }

        System.out.println(ergebnis);
    }
}