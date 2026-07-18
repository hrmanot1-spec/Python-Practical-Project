import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 


class RetailAnalyzer:

    def __init__(self):
        self.data = None

  
    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)

            print("\nDataset Loaded Successfully!")

            required_columns = [
                "Date",
                "Product",
                "Category",
                "Price",
                "Quantity Sold",
                "Total Sales"
            ]

            for column in required_columns:
                if column not in self.data.columns:
                    print("Missing Column:", column)
                    return False

            return True

        except FileNotFoundError:
            print("File Not Found!")
            return False

        except Exception as e:
            print("Error :", e)
            return False

   
    def check_missing_values(self):

        print("\nChecking Missing Values...\n")

        missing = self.data.isnull().sum()

        print(missing)

        if missing.sum() == 0:
            print("\nNo Missing Values Found.")
        else:
            print("\nCleaning Missing Values...")

            self.data["Price"].fillna(
                self.data["Price"].mean(),
                inplace=True
            )

            self.data["Quantity Sold"].fillna(
                self.data["Quantity Sold"].mean(),
                inplace=True
            )

            self.data["Product"].fillna(
                "Unknown",
                inplace=True
            )

            self.data["Category"].fillna(
                "Others",
                inplace=True
            )

            self.data["Total Sales"] = (
                self.data["Price"] *
                self.data["Quantity Sold"]
            )

            print("Missing Values Removed Successfully!")

   
    def calculate_metrics(self):

        print("\n========= SALES REPORT =========")

        total_sales = self.data["Total Sales"].sum()

        average_sales = npgettext.mean(
            self.data["Total Sales"]
        )

        popular_product = self.data.groupby(
            "Product"
        )["Quantity Sold"].sum().idxmax()

        highest_sale = self.data["Total Sales"].max()

        lowest_sale = self.data["Total Sales"].min()

        print("Total Sales :", total_sales)

        print("Average Sales :", round(average_sales, 2))

        print("Most Popular Product :", popular_product)

        print("Highest Sale :", highest_sale)

        print("Lowest Sale :", lowest_sale)

    def filter_data(self):

        print("\nAvailable Categories")

        print(self.data["Category"].unique())

        category = input("\nEnter Category : ")

        filtered = self.data[
            self.data["Category"] == category
        ]

        if len(filtered) == 0:
            print("No Data Found.")
        else:
            print(filtered)

   
    def display_summary(self):

        print("\n========= SUMMARY =========")

        print(self.data.describe())

        print("\nDataset Shape :")

        print(self.data.shape)

        print("\nFirst 5 Rows")

        print(self.data.head())


    def bar_chart(self):

        sales = self.data.groupby("Category")["Total Sales"].sum()

        """plt.figure(figsize=(8,5))

        plt.bar(sales.index, sales.values)

        plt.title("Total Sales by Category")

        plt.xlabel("Category")

        plt.ylabel("Total Sales")

        plt.grid(True)

        plt.show()"""

    def line_graph(self):

        self.data["Date"] = pd.to_datetime(self.data["Date"])

        trend = self.data.groupby("Date")["Total Sales"].sum()

        """plt.figure(figsize=(10,5))

        plt.plot(
            trend.index,
            trend.values,
            marker="o"
        )

        plt.title("Sales Trend")

        plt.xlabel("Date")

        plt.ylabel("Total Sales")

        plt.grid(True)

        plt.show()"""

  
    def heat_map(self):

        correlation = self.data[
            ["Price", "Quantity Sold", "Total Sales"]
        ].corr()

    """ plt.figure(figsize=(6,5))

        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm"
        )

        plt.title("Correlation Heatmap")

        plt.show()"""

def main():

    analyzer = RetailAnalyzer()

    file_name = input("Enter CSV File Name : ")

    if analyzer.load_data(file_name):

        analyzer.check_missing_values()

        while True:

            print("\n========== MENU ==========")
            print("1. Display Summary")
            print("2. Calculate Metrics")
            print("3. Filter Data")
            print("4. Bar Chart")
            print("5. Line Graph")
            print("6. Heatmap")
            print("7. Exit")

            choice = input("\nEnter Choice : ")

            if choice == "1":
                analyzer.display_summary()

            elif choice == "2":
                analyzer.calculate_metrics()

            elif choice == "3":
                analyzer.filter_data()

            elif choice == "4":
                analyzer.bar_chart()

            elif choice == "5":
                analyzer.line_graph()

            elif choice == "6":
                analyzer.heat_map()

            elif choice == "7":
                print("\nThank You!")
                break

            else:
                print("Invalid Choice!")


if __name__ == "__main__":
    main()        