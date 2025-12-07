import { useState } from "react";

export default function OrderForm({ selectedItem }) {
  const [customerName, setCustomerName] = useState("");
  const [quantity, setQuantity] = useState(1);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!selectedItem) return alert("Select an item first!");

    fetch(`${import.meta.env.VITE_API_URL}/orders`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        customer_name: customerName,
        menu_item_id: selectedItem.id,
        quantity,
      }),
    })
      .then((res) => res.json())
      .then(() => alert("Order placed!"))
      .catch((err) => console.error(err));
  };

  return (
    <div>
      <h2>Place Order</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Your Name"
          value={customerName}
          onChange={(e) => setCustomerName(e.target.value)}
          required
        />
        <input
          type="number"
          placeholder="Quantity"
          value={quantity}
          onChange={(e) => setQuantity(Number(e.target.value))}
          min={1}
          required
        />
        <button type="submit">Order {selectedItem ? selectedItem.name : ""}</button>
      </form>
    </div>
  );
}
