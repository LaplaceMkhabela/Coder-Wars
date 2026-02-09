import java.util.Map;
import java.util.HashMap;

public class PeteBaker {
  public static int cakes(Map<String, Integer> recipe, Map<String, Integer> available) {
    // TODO: Insert Code Here
    Map<String, Integer> totalCakes = new HashMap<>();
    int cakes = 0;
    
    for(String item: recipe.keySet()){
      
      if(available.getOrDefault(item,0) >= recipe.get(item)){
        int itemCount = available.getOrDefault(item,0) / recipe.get(item);
        cakes = itemCount;
        totalCakes.put(item,itemCount);
      }
      else{
        totalCakes.put(item,0);
      }
    }
    
    for(String item: totalCakes.keySet()){
      if(totalCakes.get(item) < cakes){
        cakes =  totalCakes.get(item);
      }
      
    }
    return cakes;
  }
}