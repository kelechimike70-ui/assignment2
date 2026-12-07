
# ==========================================
# QUESTION 1: Updating a Shipment Record
# ==========================================

shipmentRecord = ["Leather Boots", 45000, 12.5, True]

# Extract product name using positive indexing
productName = shipmentRecord[0]

# Extract verification status using negative indexing
verificationStatus = shipmentRecord[-1]

# Update unit price directly in the list
shipmentRecord[1] = 48500

# Display results
print("QUESTION 1: SHIPMENT RECORD")
print("Product Name:", productName)
print("Verification Status:", verificationStatus)
print("Updated Shipment Record:", shipmentRecord)


# ==========================================
# QUESTION 2: Daily Customer Transfers
# ==========================================

dailyTransfers = [5000, 12000, 25000, 8000, 50000, 15000]

# Slice out the middle four transfers
middleTransfers = dailyTransfers[1:5]

# Calculate smallest, largest and total
smallestTransfer = min(middleTransfers)
largestTransfer = max(middleTransfers)
totalTransfers = sum(middleTransfers)

# Display results
print("\nQUESTION 2: DAILY TRANSFERS")
print("Middle Four Transfers:", middleTransfers)
print("Smallest Transfer:", smallestTransfer)
print("Largest Transfer:", largestTransfer)
print("Total of Middle Transfers:", totalTransfers)


# ==========================================
# QUESTION 3: Delivery Batch Management
# ==========================================

deliveryBatches = [10, 25, 15, 30]

# Add batch 50 to the end
deliveryBatches.append(50)

# Insert priority batch 20 into the second position
deliveryBatches.insert(1, 20)

# Extend the list with incoming batches
deliveryBatches.extend([40, 35])

# Remove batch 15 by value
deliveryBatches.remove(15)

# Remove the final batch
removedBatch = deliveryBatches.pop()

# Arrange remaining batches in descending order
deliveryBatches.sort(reverse=True)

# Display results
print("\nQUESTION 3: DELIVERY BATCHES")
print("Removed Final Batch:", removedBatch)
print("Batches in Descending Order:", deliveryBatches)


# ==========================================
# QUESTION 4: Workshop Attendance
# ==========================================

morningAttendees = ["Chinedu", "Amaka", "Emeka"]
afternoonAttendees = ["Ngozi", "Tunde", "Kemi"]

# Merge both lists into one attendance list
unifiedAttendance = morningAttendees + afternoonAttendees

# Create a nested master schedule
masterSchedule = [morningAttendees, afternoonAttendees]

# Extract Tunde using chained indexing
tundeName = masterSchedule[1][1]

# Check the top-level length of the nested schedule
scheduleLength = len(masterSchedule)

# Display results
print("\nQUESTION 4: WORKSHOP ATTENDANCE")
print("Unified Attendance:", unifiedAttendance)
print("Nested Master Schedule:", masterSchedule)
print("Extracted Attendee:", tundeName)
print("Top-Level Schedule Length:", scheduleLength)


# ==========================================
# QUESTION 5: String and List Modification
# ==========================================

rawProductTag = "Aba-Leather-2025"
validYears = [2024, 2025, 2026]

# Try to modify the string directly
print("\nQUESTION 5: STRING MODIFICATION")

try:
    rawProductTag[12] = "6"

except TypeError as error:
    print("String Modification Error:", error)

# Update the list directly in-place
validYears[1] = 2025

# Get the final year from the list
latestYear = validYears[-1]

# Construct a new product tag
updatedProductTag = "Aba-Leather-" + str(latestYear)

# Display results
print("Original Product Tag:", rawProductTag)
print("Updated Valid Years:", validYears)
print("Latest Year:", latestYear)
print("Updated Product Tag:", updatedProductTag)
