#!/usr/bin/env python
# coding: utf-8

# ## nb_fabric_notebook_prints
# 
# New notebook

# In[1]:


print("\n--- Basic Colors ---")
print("\x1b[30mBlack Text\x1b[0m")
print("\x1b[31mRed Text\x1b[0m")
print("\x1b[32mGreen Text\x1b[0m")
print("\x1b[33mYellow Text\x1b[0m")
print("\x1b[34mBlue Text\x1b[0m")
print("\x1b[35mMagenta Text\x1b[0m")
print("\x1b[36mCyan Text\x1b[0m")

print("\n--- Bright Colors ---")
print("\x1b[90mBright Black (Gray) Text\x1b[0m")
print("\x1b[91mBright Red Text\x1b[0m")
print("\x1b[92mBright Green Text\x1b[0m")
print("\x1b[93mBright Yellow Text\x1b[0m")
print("\x1b[94mBright Blue Text\x1b[0m")
print("\x1b[95mBright Magenta Text\x1b[0m")
print("\x1b[96mBright Cyan Text\x1b[0m")
print("\x1b[97mBright White Text\x1b[0m")

print("\n--- Background Colors ---")
print("\x1b[41mRed Background\x1b[0m")
print("\x1b[42mGreen Background\x1b[0m")
print("\x1b[43mYellow Background\x1b[0m")
print("\x1b[44mBlue Background\x1b[0m")
print("\x1b[45mMagenta Background\x1b[0m")
print("\x1b[46mCyan Background\x1b[0m")
print("\x1b[47mWhite Background\x1b[0m")

print("\n--- Text Formatting ---")
print("\x1b[1mBold Text\x1b[0m")
print("\x1b[2mDim Text\x1b[0m")
print("\x1b[3mItalic Text\x1b[0m")
print("\x1b[4mUnderlined Text\x1b[0m")
print("\x1b[5mBlinking Text\x1b[0m")
print("\x1b[8mHidden (Invisible) Text\x1b[0m - You shouldn't see this!")

print("\n--- Combining Multiple Effects ---")
print("\x1b[5;41mBlinking, Red Background Text\x1b[0m")
print("\x1b[3;32mItalic Green Text\x1b[0m")
print("\x1b[4;93mUnderlined, Bright Yellow\x1b[0m")


# In[2]:


print("=== SYSTEM GUIDELINES ===")
print("1. Welcome to the system. Please follow the guidelines carefully.")
print("2. WARNING: Your disk space is below 10%. Consider freeing up space.")
print("3. SUCCESS: Your files have been uploaded successfully.")
print("4. ERROR: Connection to the server failed. Please check your internet.")
print("5. IMPORTANT: Always back up your data to prevent loss.")
print("6. INFO: Updates will be applied during maintenance hours.")
print("-" * 50)

print("\x1b[1m=== SYSTEM GUIDELINES ===\x1b[0m")
print("\x1b[1;34m1. Welcome to the system. Please follow the guidelines carefully.\x1b[0m")
print("\x1b[1;33m2. WARNING: Your disk space is below 10%. Consider freeing up space.\x1b[0m")
print("\x1b[1;32m3. SUCCESS: Your files have been uploaded successfully.\x1b[0m")
print("\x1b[1;31m4. ERROR: Connection to the server failed. Please check your internet.\x1b[0m")
print("\x1b[1;35m5. IMPORTANT: Always back up your data to prevent loss.\x1b[0m")
print("\x1b[1;36m6. INFO: Updates will be applied during maintenance hours.\x1b[0m")
print("-" * 50)

print("\x1b[46;1m=== SYSTEM GUIDELINES ===\x1b[0m")
print("\x1b[1;34m1. Welcome to the system. Please follow the guidelines carefully.\x1b[0m")
print("\x1b[5;43;30m2. WARNING:\x1b[0m \x1b[33mYour disk space is below \x1b[1m10%\x1b[33m. Consider freeing up space.\x1b[0m")
print("\x1b[5;42;30m3. SUCCESS:\x1b[0m \x1b[32mYour \x1b[1mfiles\x1b[32m have been uploaded successfully.\x1b[0m")
print("\x1b[5;41;30m4. ERROR:\x1b[0m \x1b[31mConnection to the \x1b[1mserver\x1b[31m failed. Please check your \x1b[1minternet\x1b[0m.\x1b[0m")
print("\x1b[5;45;30m5. IMPORTANT:\x1b[0m \x1b[35mAlways back up your \x1b[1mdata\x1b[35m to prevent loss.\x1b[0m")
print("\x1b[5;46;30m6. INFO:\x1b[0m \x1b[36mUpdates will be applied during \x1b[1mmaintenance\x1b[36m hours.\x1b[0m")
print("-" * 50)


# # 🌟 **Markdown Formatting with Colors!** 🎨
# 
# ## 🔴 **Red Text**
# <span style="color:red">This text is red!</span>
# 
# ## 🟢 **Green Text**
# <span style="color:green">This text is green!</span>
# 
# ## 🔵 **Blue Text**
# <span style="color:blue">This text is blue!</span>
# 
# ## ⚠️ **Bold, Italics, and Underline**
# - **This is bold text**
# - *This is italic text*
# - <u>This is underlined text</u>
# 
# ## 🎨 **Mixing Colors and Formats**
# - **🔴 <span style="color:red">Bold & Red Text</span>**
# - *🟢 <span style="color:green">Italic & Green Text</span>*
# - <u>🔵 <span style="color:blue">Underlined & Blue Text</span></u>
# 
# ## 🔥 **Colorful Warning Box**
# <span style="color:white; background-color:red; padding:5px; border-radius:5px;">⚠️ WARNING: This is a red alert!</span>
# 
# ## ✅ **Colorful Success Box**
# <span style="color:white; background-color:green; padding:5px; border-radius:5px;">✅ SUCCESS: Operation completed successfully!</span>
# 
