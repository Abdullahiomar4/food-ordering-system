import { useEffect, useState } from "react";
const API_URL = "http://127.0.0.1:5000/api";

function App() {
  const [categories, setCategories] = useState([]);
  const [menuItems, setMenuItems] = useState([]);
  const [orders, setOrders] = useState([]);
  const [selectedItem, setSelectedItem] = useState(null);
  const [quantity, setQuantity] = useState(1);

  const fetchData = () => {
    fetch(`${API_URL}/categories`)
      .then((res) => res.json())
      .then(setCategories);

    fetch(`${API_URL}/menu_items`)
      .then((res) => res.json())
      .then(setMenuItems);

    fetch(`${API_URL}/orders`)
      .then((res) => res.json())
      .then(setOrders);
  };

  useEffect(() => { fetchData(); }, []);

  const handleAddToOrder = (item) => { setSelectedItem(item); setQuantity(1); };

  const placeOrder = () => {
    if (!selectedItem) return alert("Select an item first!");
    if (quantity < 1) return alert("Quantity must be at least 1!");
    fetch(`${API_URL}/orders`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ menu_item_id: selectedItem.id, quantity }),
    }).then(() => { fetchData(); setSelectedItem(null); setQuantity(1); });
  };

  const deleteOrder = (id) => fetch(`${API_URL}/orders/${id}`, { method: "DELETE" }).then(fetchData);
  const editOrder = (order) => {
    const value = prompt("Enter new quantity:", order.quantity);
    if (!value) return;
    const newQuantity = parseInt(value);
    if (!newQuantity || newQuantity < 1) return alert("Invalid quantity");
    fetch(`${API_URL}/orders/${order.id}`, {
      method: "PUT",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ quantity: newQuantity }),
    }).then(fetchData);
  };

  return (
    <div className="container">
      <h1>🍽 Food Ordering System</h1>

      <h2>Categories</h2>
      <div className="card-container">
        {categories.map(c => <div key={c.id} className="card category">{c.name}</div>)}
      </div>

      <h2>Menu Items</h2>
      <div className="card-container">
        {menuItems.map(m => (
          <div key={m.id} className={`card menu-item ${selectedItem?.id===m.id?"selected":""}`}>
            <strong>{m.name}</strong> - ${Number(m.price).toFixed(2)}
            <span className="category-label">{m.category_name}</span>
            <button onClick={()=>handleAddToOrder(m)}>Add to Order</button>
          </div>
        ))}
      </div>

      <h2>Place an Order</h2>
      {selectedItem ? (
        <div className="order-form">
          <p>Ordering: <strong>{selectedItem.name}</strong></p>
          <input type="number" min="1" value={quantity} onChange={e=>setQuantity(Number(e.target.value))}/>
          <button onClick={placeOrder}>Place Order</button>
        </div>
      ) : <p>Select a menu item to order.</p>}

      <h2>Orders</h2>
      <div className="card-container">
        {orders.length===0?<p>No orders yet.</p>:orders.map(o=>(
          <div key={o.id} className="card order">
            <p>{o.customer_name} ordered {o.quantity} × {o.menu_item_name}</p>
            <button onClick={()=>editOrder(o)}>Edit</button>
            <button onClick={()=>deleteOrder(o.id)}>Delete</button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
