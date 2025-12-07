import { useEffect, useState } from "react";

export default function MenuItems({ categoryId, onSelectItem }) {
  const [items, setItems] = useState([]);

  useEffect(() => {
    if (!categoryId) return;

    fetch(`${import.meta.env.VITE_API_URL}/menu_items?category_id=${categoryId}`)
      .then((res) => res.json())
      .then((data) => setItems(data));
  }, [categoryId]);

  return (
    <div>
      <h2>Menu Items</h2>
      <ul>
        {items.map((item) => (
          <li key={item.id}>
            {item.name} - ${item.price.toFixed(2)}
            <button onClick={() => onSelectItem(item)}>Order</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
