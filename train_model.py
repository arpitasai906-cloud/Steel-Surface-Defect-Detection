import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator


# Training data
train_datagen = ImageDataGenerator(
    rescale=1./255
   
)

train_data = train_datagen.flow_from_directory(
    'train/images',
    target_size=(224,224),
    batch_size=32,
    class_mode='categorical'
)
print(train_data.class_indices)
# Validation data
val_datagen = ImageDataGenerator(rescale=1./255)

val_data = val_datagen.flow_from_directory(
    'validation/images',
    target_size=(224,224),
    batch_size=32,
    class_mode='categorical'
)

# CNN Model
model = tf.keras.Sequential([
    tf.keras.layers.Conv2D(32,(3,3),activation='relu',input_shape=(224,224,3)),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.Conv2D(64,(3,3),activation='relu'),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.Flatten(),

    tf.keras.layers.Dense(128,activation='relu'),

    tf.keras.layers.Dense(6,activation='softmax')
])

# Compile
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)


# Train model
history = model.fit(
    train_data,
    validation_data=val_data,
    epochs=10,
    
)
print("Final Training Accuracy:",
      history.history['accuracy'][-1])

print("Final Validation Accuracy:",
      history.history['val_accuracy'][-1])

# Save model
model.save("backend/defect_model.h5")

print("Model saved successfully!")